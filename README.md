# Student Portal (Django)

A Django portal for an educational institution built on a **custom user model**, with student and teacher accounts and profiles.

## Features

- Custom `User` model with `Student` and `Teacher` user types and their own managers
- Student and teacher profiles (photo, university, major, …)
- **Students:** login, profile view and update, list of their courses with the teacher
- **Teachers:** login, profile view and update, their courses with the list of enrolled students
- Courses with a teacher and enrolled students, managed from the Django admin
- Change password and logout for both roles

## Tech stack

Python · Django · SQLite · Bootstrap

## Project structure

```
edu_instituation/   # project settings and root URLs
user/               # custom user model, profiles, views and templates
```

## Getting started

```bash
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

> For anything beyond local development, set the `DJANGO_SECRET_KEY` environment variable and `DJANGO_DEBUG=False`.

The portal pages live under `/users/`: `/users/student_login/` and `/users/teacher_login/`.

Create students and teachers from the Django admin (`/admin/` → Students / Teachers) and assign them to courses.
