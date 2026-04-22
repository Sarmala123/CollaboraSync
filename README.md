
# CollaboraSync

CollaboraSync is a Django-based task and project management system designed to help teams collaborate efficiently by organizing projects, managing tasks, and tracking progress in a structured workflow environment.


## Overview

This application provides a centralized platform where users can create projects, assign tasks, manage deadlines, and communicate within teams. It supports role-based access and is structured to simulate real-world collaborative software systems.

The system is built using Django with modular applications for accounts, projects, tasks, chat, notifications, and analytics.

## Features

* User authentication and account management
* Role-based access control (admin, manager, team members)
* Project creation and management
* Task creation, assignment, and tracking
* Kanban-style task workflow
* Calendar-based task visibility
* Real-time notifications
* Team chat functionality
* File attachments and comments on tasks
* Basic analytics and reporting


## Tech Stack

* Python
* Django
* Django Channels (for real-time features)
* SQLite (default development database)
* HTML, CSS, JavaScript
* Docker (optional setup support)


## Project Structure

* `apps/` – Contains modular Django applications
* `task_management/` – Main project configuration
* `templates/` – HTML templates
* `static/` – CSS, JS, and assets
* `media/` – Uploaded files
* `Dockerfile / docker-compose.yml` – Container setup


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sarmala123/CollaboraSync.git
cd CollaboraSync
```


### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate
```


### 3. Install dependencies

```bash
pip install -r project_requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```


### 5. Create superuser

```bash
python manage.py createsuperuser
```


### 6. Run development server

```bash
python manage.py runserver
```


## Usage

* Log in using admin or created user account
* Create projects and assign team members
* Add and manage tasks under projects
* Track progress using Kanban board
* Use chat and notifications for collaboration


## Notes

* This project is intended for educational and academic purposes
* Some real-time features require Django Channels configuration
* Media and static files should be configured properly for production use


## Author

Sarmala Tamang


## License

This project is for academic use. No commercial license applied.

