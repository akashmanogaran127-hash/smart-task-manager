 Smart Task Management System

A full-stack web application built using HTML,CSS,javascript,Python, Flask, PostgreSQL, WebSockets, Pandas, and NumPy.  
This project helps users manage daily tasks with real-time updates and analytics support.

---

##  Project Overview

The Smart Task Management System allows users to:
- Register and login securely
- Create and manage tasks
- Update task status (Pending / Completed)
- Delete tasks
- View real-time updates
- Analyze task performance using data analytics

---

##  Features

###  Authentication System
- User Registration
- User Login
- Session handled using user_id

---

###  Task Management (CRUD Operations)
- Add new tasks
- View all tasks by user
- Update task status
- Delete tasks

Each task contains:
- Title
- Description
- Priority (Low / Medium / High)
- Status (Pending / Completed)
- Created Date

---

###  Real-Time Updates (WebSockets)
- Instant updates when tasks are added, updated, or deleted
- Live communication between frontend and backend

---

### Analytics Module (Pandas + NumPy)
- Total number of tasks
- Completed tasks count
- Pending tasks count
- Completion percentage

---

###  Database (PostgreSQL)
- User data stored securely
- Task data linked with users
- Efficient relational structure

---

##  Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-SocketIO
- PostgreSQL
- Pandas
- NumPy
- HTML, CSS, JavaScript

---

##  Project Structure


app/
│
├── models/
│ ├── user.py
│ └── task.py
│
├── routes/
│ ├── auth.py
│ └── task.py
│
├── services/
│ └── analytics.py
│
├── static/
│ ├── app.js
│ └── style.css
│
├── templates/
│ ├── login.html
│ ├── register.html
│ └── dashboard.html
│
├── config.py
├── init.py
run.py


---

##  Setup Instructions

### 1️ Clone Repository
```
git clone https://github.com/akashmanogaran127-hash/smart-task-manager.git
cd smart-task-manager

pip install -r requirements.txt


Create a .env file:
echo SECRET_KEY=secret-key
echo DATABASE_URL=database-url


python run.py

```

API Endpoints

Authentication

POST /register

POST /login


Tasks

POST /tasks

GET /tasks/<user_id>

PUT /tasks/<task_id>


DELETE /tasks/<task_id>



Author

Akash
