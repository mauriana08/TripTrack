from flask import Flask, render_template, request, session, redirect, url_for
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or "triptrack-local-development-key"

database_url = os.environ.get("DATABASE_URL")

if database_url:
    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql://", 1
        )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///triptrack.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)


trip_members = db.Table(
    "trip_members",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"), primary_key=True),
    db.Column("trip_id", db.Integer, db.ForeignKey("trip.id"), primary_key=True)
)


class Trip(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    destination = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    members = db.relationship(
        "User",
        secondary=trip_members,
        backref="trips"
    )


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    due_date = db.Column(db.String(20), nullable=False)
    completed = db.Column(db.Boolean, default=False)

    trip_id = db.Column(
        db.Integer,
        db.ForeignKey("trip.id"),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    user = db.relationship("User")


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")





@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        
        if user is None:
            return render_template(
                "login.html",
                error="Invalid username or password. Please try again."
            )

        
        if user.password.startswith(("scrypt:", "pbkdf2:")):
            password_is_correct = check_password_hash(
                user.password, password
            )
        else:
            
            password_is_correct = user.password == password

            
            if password_is_correct:
                user.password = generate_password_hash(password)
                db.session.commit()

        
        if not password_is_correct:
            return render_template(
                "login.html",
                error="Invalid username or password. Please try again."
            )

        
        session["user_id"] = user.id
        session["username"] = user.username

        return redirect(url_for("trips"))

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Check password length
        if len(password) < 8:
            return render_template(
                "register.html",
                error="Password must be at least 8 characters long."
            )
        
        if password != confirm_password:
            return render_template(
                "register.html",
                error="Passwords do not match!"
            )

        
        existing_username = User.query.filter_by(
            username=username
        ).first()

        if existing_username:
            return render_template(
                "register.html",
                error="That username is already taken."
            )

        
        existing_email = User.query.filter_by(
            email=email
        ).first()

        if existing_email:
            return render_template(
                "register.html",
                error="That email is already registered."
            )

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/trips", methods=["GET", "POST"])
def trips():
    if "user_id" not in session:
        return "Please log in to view your trips."

    if request.method == "POST":
        name = request.form["name"]
        destination = request.form["destination"]
        date = request.form["date"]

        new_trip = Trip(
            name=name,
            destination=destination,
            date=date,
            user_id=session["user_id"]
        )

        current_user = User.query.get(session["user_id"])
        new_trip.members.append(current_user)

        db.session.add(new_trip)
        db.session.commit()

        return redirect(url_for("trips"))

        return "Trip successfully created!"

    current_user = User.query.get(session["user_id"])

    user_trips = current_user.trips

    return render_template("trips.html", trips=user_trips)


@app.route("/trips/edit/<int:trip_id>", methods=["GET", "POST"])
def edit_trip(trip_id):
    if "user_id" not in session:
        return "Please log in to edit your trips."

    trip = Trip.query.filter_by(
        id=trip_id,
        user_id=session["user_id"]
    ).first_or_404()

    if request.method == "POST":
        trip.name = request.form["name"]
        trip.destination = request.form["destination"]
        trip.date = request.form["date"]

        db.session.commit()

        return redirect(url_for("trips"))

        return "Trip updated successfully!"

    return render_template("edit_trip.html", trip=trip)



@app.route("/trips/delete/<int:trip_id>")
def delete_trip(trip_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    trip = Trip.query.filter_by(
        id=trip_id,
        user_id=session["user_id"]
    ).first_or_404()

    db.session.delete(trip)
    db.session.commit()

    return redirect(url_for("trips"))


@app.route("/trips/<int:trip_id>/members", methods=["GET", "POST"])
def trip_members_page(trip_id):
    if "user_id" not in session:
        return "Please log in to manage trip members."

    trip = Trip.query.filter_by(
        id=trip_id,
        user_id=session["user_id"]
    ).first_or_404()

    users = User.query.filter(
        ~User.id.in_([member.id for member in trip.members])
    ).all()

    if request.method == "POST":
        user_id = request.form["user_id"]

        user = User.query.get(user_id)

        if user not in trip.members:
            trip.members.append(user)
            db.session.commit()

        return redirect(url_for("trip_members_page", trip_id=trip.id))

    return render_template(
        "trip_members.html",
        trip=trip,
        users=users
    )


@app.route("/trips/<int:trip_id>/tasks/add", methods=["GET", "POST"])
def add_task(trip_id):
    if "user_id" not in session:
        return "Please log in to add tasks."

    trip = Trip.query.filter_by(
        id=trip_id,
        user_id=session["user_id"]
    ).first_or_404()

    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        due_date = request.form["due_date"]
        user_id = request.form["user_id"]

        new_task = Task(
            name=name,
            description=description,
            due_date=due_date,
            trip_id=trip.id,
            user_id=user_id
        )

        db.session.add(new_task)
        db.session.commit()

        return redirect(url_for("trips"))

        return "Task successfully created!"

    return render_template("add_task.html", trip=trip)


@app.route("/trips/<int:trip_id>/tasks")
def trip_tasks(trip_id):
    if "user_id" not in session:
        return "Please log in to view tasks."

    trip = Trip.query.get_or_404(trip_id)

    current_user = User.query.get(session["user_id"])

    if current_user not in trip.members:
        return "You are not a member of this trip."

    tasks = Task.query.filter_by(
        trip_id=trip.id,
        user_id=session["user_id"]
    ).all()

    today = datetime.today().date()

    for task in tasks:
        due_date = datetime.strptime(task.due_date, "%Y-%m-%d").date()
        task.days_until_due = (due_date - today).days

    return render_template(
        "tasks.html",
        trip=trip,
        tasks=tasks
    )

@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    if "user_id" not in session:
        return "Please log in to complete tasks."

    task = Task.query.filter_by(
        id=task_id,
        user_id=session["user_id"]
    ).first_or_404()

    task.completed = True

    db.session.commit()

    return redirect(url_for("trip_tasks", trip_id=task.trip_id))


@app.route("/logout")
def logout():
    session.pop("user_id", None)
    session.pop("username", None)

    return redirect(url_for("home"))


@app.route("/users")
def users():
    all_users = User.query.all()

    user_list = ""

    for user in all_users:
        user_list += f"{user.username} - {user.email}<br>"

    return user_list

@app.route("/database-check")
def database_check():
    from sqlalchemy import text

    try:
        result = db.session.execute(
            text("""
                SELECT
                    current_database(),
                    current_schema(),
                    to_regclass('public."user"')
            """)
        ).fetchone()

        return {
            "database": result[0],
            "schema": result[1],
            "user_table": str(result[2])
        }

    except Exception as e:
        db.session.rollback()
        app.logger.exception("Database diagnostic failed")
        return {"error": "Database diagnostic failed"}, 500
    
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=False)