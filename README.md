# TripTrack

**Plan together. Stay accountable.**

TripTrack is a Flask web application that helps travelers organize trip-related tasks and stay accountable while preparing for a trip.

## Project Overview

Planning a trip can be challenging when people are balancing everyday responsibilities. TripTrack provides a shared space where trip members can organize tasks, assign responsibilities, and track progress.

## Features

- User registration, login, and logout
- Create, edit, and delete trips
- Add members to trips without duplicate memberships
- Create tasks with descriptions, assigned users, and due dates
- Allow users to mark their own assigned tasks as complete
- View upcoming and overdue tasks
- Receive reminders five days before task due dates
- Highlight approaching deadlines
- Protect private trips and restrict unauthorized access

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- Jinja2

## Requirements

- Python 3
- pip
- Git (for cloning the repository)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mauriana08/TripTrack
   ```

2. Open the project folder:

   ```bash
   cd TripTrack
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the environment on Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Running the Application

Set a secret key in your terminal before starting the application.

For PowerShell:

```powershell
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```

Start the application:

```bash
python app.py
```

Open your browser and visit:

`http://127.0.0.1:5000/`

## Database

TripTrack uses SQLite for local data storage. The database is created locally and is not included in the GitHub repository.

## Security

- Passwords are stored using password hashing.
- Users must log in to access their saved trips.
- Trip access is restricted to authorized members.
- Users can only complete tasks assigned to themselves.
- Secret configuration values are kept outside the source code.

## Project Purpose

TripTrack was developed as a senior mastery project to demonstrate skills in Python programming, Flask application development, database management, user authentication, and web development.

## Future Improvements

Future versions may include additional planning tools, improved notifications, and other features that make coordinating trips easier.