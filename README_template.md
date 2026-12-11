# TripTrack
> A webapp that helps users hold themselves accountable for planning/completing errands for trips.

## Overview
> Many people underestimate the process of planning for a trip as they try to balance their plans and everyday tasks they need to do like work. TripTrack sets tasks that each user apart of a trip needs to do and reminds them when they need to be done before the trip to ensure enjoyment during their travels rather than stress. This webapp is for anyone who enjoys traveling but are busy and forgetful of their errands.

## Prerequisites + Install
>Before installing TripTrack, make sure you have the following:
>* **Python 3:** Required to run the application.
>* **pip:** Python's package installer, used to install dependencies.
>* **Visual Studio Code (VS Code):** Recommended for viewing and editing the project files.
>* **Command Prompt or Terminal:** Used to run installation commands.
>* **Git:** Optional; only needed if you plan to clone the project using Git.

>Follow these steps to set up TripTrack on your computer.
>Download the TripTrack project files and open the project folder in VS Code.
>In VS Code, select **Terminal → New Terminal**.
>Make sure the terminal is open in the main TripTrack project folder, where `app.py` is located.

>Run the following command to create a virtual environment:
>```bash
>python -m venv venv
>```
>Activate the Virtual Environment
>**Windows Command Prompt:**
>```bat
>venv\Scripts\activate.bat
>```
>**Windows PowerShell:**
>```powershell
>.\venv\Scripts\Activate.ps1
>```

>Install the required packages with:
>```bash
>python -m pip install -r requirements.txt
>```
>```bash
>python -m pip install Flask Flask-SQLAlchemy
>```

>Start the application with:
>```bash
>python app.py
>```

>Open the following address in your web browser:
>http://127.0.0.1:5000/
>You can now register an account, log in, and begin planning trips with TripTrack.
>When you are finished, return to the terminal and press **Ctrl + C** to stop the application.

>TripTrack uses SQLite to store application data. The database file is named `triptrack.db` and is created or used by the application as configured.
>**Note:** Keep your database file safe, and do not share it if it contains personal or test-account information.

## Quick Start
>Follow these steps to start using TripTrack.

>Open a terminal in the TripTrack project folder, activate your virtual environment, and run:
>```bash
>python app.py
>```

>Open your web browser and visit:
>http://127.0.0.1:5000/

>* Select **Register** to create a new account.
>* Enter the required registration information.
>* Log in using your new account.

>* Navigate to **My Trips**.
>* Create a trip by entering its name, destination, and date.
>* Save your trip to view it in your trip list.

>* Add members to your trip so they can participate in planning.
>* Create tasks with a name, description, assigned person, and due date.
>* View your assigned tasks and mark them complete when finished.

>Stay on Track
>Check your task list regularly for upcoming and overdue tasks. TripTrack highlights tasks approaching their due dates and reminds users about tasks due soon.

>When you finish using TripTrack, return to the terminal and press **Ctrl + C**.
>**You're ready to plan together and stay accountable with TripTrack!**

## Usage Examples
>TripTrack helps users organize trips, coordinate with other members, and keep track of tasks before a trip.

>Example 1: Create a Trip
>A user wants to organize a vacation to Orlando, Florida.
>1. Log in to TripTrack.
>2. Navigate to **My Trips**.
>3. Create a trip named `Orlando Vacation`.
>4. Enter `Orlando, Florida` as the destination.
>5. Select the planned trip date.
>6. Save the trip.
>The trip is saved and appears in the user's trip list.

>Example 2: Add Trip Members
>The trip organizer wants friends or family members to help prepare for the vacation.
>1. Open the saved trip.
>2. Navigate to the trip members section.
>3. Add existing TripTrack users to the trip.
>4. Confirm that each member appears in the member list.
>Trip members can participate in planning according to the application's access permissions.

>Example 3: Create and Assign a Task
>The group needs to make hotel arrangements before traveling.
>1. Open the trip's task section.
>2. Create a task named `Confirm Hotel Reservation`.
>3. Add a description explaining what needs to be done.
>4. Assign the task to a trip member.
>5. Set a due date.
>6. Save the task.
>The assigned member can view the task and track its completion.

>Example 4: Complete a Task
>After confirming the hotel reservation, the assigned member can:
>1. Open their assigned task list.
>2. Find `Confirm Hotel Reservation`.
>3. Mark the task as complete.
>TripTrack updates the task's completion status.

>Example 5: Check Upcoming Tasks
>A user wants to make sure nothing is forgotten before the trip.
>1. Log in to TripTrack.
>2. Review the task list for upcoming and overdue tasks.
>3. Look for tasks approaching their due dates.
>4. Prioritize unfinished tasks highlighted with a red warning.
>TripTrack helps users identify tasks that need attention, including tasks due within five days.

>Example 6: Edit or Delete a Trip
>If travel plans change, the trip owner can manage the saved trip.
>* **Edit:** Update the trip's name, destination, or date.
>* **Delete:** Remove a trip that is no longer needed.
>Only authorized users should be able to make changes to a trip.

>Example Trip Planning Scenario
>A group is preparing for an upcoming vacation. The organizer creates a trip, adds members, and assigns tasks such as confirming hotel reservations and preparing travel arrangements. Each member reviews their assigned tasks and marks them complete when finished.
>By checking upcoming deadlines, the group can stay organized and share responsibility for preparing for the trip.
>**TripTrack's goal is to make trip planning more organized, collaborative, and accountable.**

## Configuration
>TripTrack uses Python, Flask, and SQLite. The application runs locally and stores trip, member, and task information in its database.

>The application is configured in `app.py`.
>Before running TripTrack, verify that:
>* Flask is installed in your virtual environment.
>* The application is configured to use the SQLite database.
>* The database connection points to the intended database file.
>* The application runs in local development mode.

>TripTrack uses SQLite for data storage.

>| Setting           | Description                                               |
>| ----------------- | --------------------------------------------------------- |
>| Database type     | SQLite                                                    |
>| Database file     | `triptrack.db`                                            |
>| Database location | Project directory, depending on application configuration |

>The database stores application information such as user accounts, trips, trip members, and tasks.

>If environment variables are configured, use them to store sensitive settings, such as the Flask secret key.

>Example configuration:
>```text
>SECRET_KEY=your-secret-key
>```

>Replace the placeholder with a secure, randomly generated value. Do not publish your real secret key in the README or commit it to version control.
>**Note:** Only configure environment variables if your application is set up to read them.

>For local development:
>* Run the application from the TripTrack project directory.
>* Activate the Python virtual environment before installing dependencies or starting the app.
>* Use Flask's development server only for local testing.
>* Keep personal information and real account credentials out of screenshots and shared files.

## Contributing
>Thank you for your interest in contributing to TripTrack! Suggestions, feedback, and ideas for improvement are welcome.

>How to Contribute
>You can contribute to TripTrack in the following ways:
>Report Bugs: Describe any errors or unexpected behavior you encounter.
>Suggest Features: Recommend features that could improve trip planning, task management, or shared accountability.
>Improve Documentation: Suggest corrections or improvements to the README or other project documentation.
>Share Feedback: Provide ideas for making TripTrack easier to use and more helpful.

>Guidelines
>When sharing feedback or suggesting changes, please:
>Clearly explain your suggestion or the problem you encountered.
>Provide steps to reproduce a bug, when applicable.
>Explain how your suggestion could improve TripTrack.
>Be respectful and constructive when providing feedback.
>Avoid sharing passwords, personal information, or other sensitive data.

>Submitting Suggestions
>Please contact the project developer using the contact information provided in the Support & Contact section of this README.

>Project Goals
>Contributions should support TripTrack's goal of helping people organize trips, manage assigned tasks, remember deadlines, and stay accountable to other trip members.
>Thank you for helping make TripTrack better!

## License
>Copyright (c) 2026 Mauriana Cotton
>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell cop ies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Support / Contact
>If you have questions, encounter a problem, or have suggestions for improving TripTrack, please use the contact options below.

>How to Get Support
>Bug Reports: Describe the issue, what you were doing when it happened, and any error messages you received.
>Feature Suggestions: Share ideas for features or improvements that could make TripTrack more useful.
>General Questions: Reach out using the contact information listed below.

>Contact Information
>Project: TripTrack
>Project Developer: Mauriana Cotton
>Email: mauriana699@gmail.com
>Thank you for your interest in TripTrack! Your feedback and suggestions are appreciated.
