🎯 Project Title: Event Announcement Web App (Flask + SQLite + Bootstrap)
📋 Project Overview

Build a college event announcement web application where:

Admin can create events and post live announcements.

Students can view all upcoming events on the main page.

Students can register for any event by submitting their name, email, branch, and batch.

Admin can view all registered students for each event.

The app should be simple, fully functional, and responsive using Bootstrap.

🧩 Tech Stack

Backend: Flask (Python)

Frontend: HTML5, CSS3, Bootstrap 5

Database: SQLite

ORM: SQLAlchemy (Flask-SQLAlchemy)

Template Engine: Jinja2

⚙️ Features and Requirements
1. Home Page (/)

Display all active events.

Each event card shows:

Event title

Date & Time

Description (short)

“Join Event” button.

2. Event Registration Page (/register/<event_id>)

Student fills:

Name

Email

Branch

Batch (Dropdown: e.g., 2019–20, 2020–21, etc.)

On submit → Save to database (table: registrations) linked with event ID.

3. Admin Dashboard (/admin)

Admin login (simple static username/password for now).

Admin can:

Create new event (title, description, date, time).

View list of created events.

Click an event → See all registered students with details.

4. Database Schema

Tables:

events

id (int, primary key)

title (text)

description (text)

date (text)

time (text)

registrations

id (int, primary key)

event_id (foreign key to events)

name (text)

email (text)

branch (text)

batch (text)

🧠 Implementation Steps

Setup Flask Project

app.py as the main file.

Initialize Flask app and SQLite DB using SQLAlchemy.

Create models for Event and Registration.

Templates Folder

base.html → include Bootstrap CSS/JS and navbar.

index.html → display all events.

register.html → student registration form.

admin_login.html → admin login form.

admin_dashboard.html → show events and “Add Event” form.

admin_event_details.html → show list of registered students for one event.

Static Folder

static/css/style.css for minor styling.

Routes

/ → list all events.

/register/<event_id> → show registration form.

/admin → admin login.

/admin/dashboard → admin home page.

/admin/add_event → POST route to add new events.

/admin/event/<id> → show registered students.

Validation

Prevent duplicate registrations by checking email + event_id.

Use Bootstrap alerts for success/error messages.

Styling

Use Bootstrap cards, forms, and tables.

Keep design simple and mobile responsive.

Testing

Run with flask run.

Verify CRUD (Create, Read) for both admin and student workflows.

🚀 How to Run
# Step 1: Create virtual environment
python -m venv venv
venv\Scripts\activate   # On Windows

# Step 2: Install dependencies
pip install flask flask_sqlalchemy

# Step 3: Run the app
python app.py


Open http://localhost:5000
 in your browser.

✅ Optional Enhancements

Add event image upload feature.

Add search or filter by branch or batch.

Add pagination for event list.

Add admin authentication using Flask-Login.