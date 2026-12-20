@'
# Workora Python Internship – Task 7
## To-Do Web Application using Flask

A simple and user-friendly To-Do Web Application developed using Python, Flask and SQLite as part of the Workora Python Development Internship.

The application allows users to create tasks, set optional due dates, mark tasks as completed, undo completed tasks, delete tasks and retrieve task information through a JSON API.

## Features

- Add new tasks with optional due dates.
- Mark tasks as completed or reopen them.
- Delete tasks.
- Display open tasks before completed tasks.
- Sort tasks by due date.
- Validate empty titles and duplicate tasks.
- Validate date format and prevent past due dates.
- Display friendly validation messages.
- REST-style JSON API at `/api/tasks`.
- Store task information using SQLite.
- Secure SQL queries using parameterized statements.
- POST requests for task modifications.
- Friendly 404 error page.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2
- JSON
- Git and GitHub

## Project Structure

```text
starter/
│
├── app.py
├── db.py
├── forms.py
├── schema.sql
├── requirements.txt
├── check.py
├── README.md
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── not_found.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── list.png
    ├── error.png
    └── api.png