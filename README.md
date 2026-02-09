# Quiz Builder API

A RESTful backend API that allows authenticated users to create quizzes, publish them, and let other users solve them with weighted scoring logic.

This project was built as part of a technical screening task.

---

## Features

- JWT-based authentication (register, login, refresh)
- Quiz creation with nested questions and answer options
- Supports:
  - Single correct answer questions
  - Multiple correct answers questions with weighted scoring
- Quiz publishing and edit restrictions
- Secure quiz submission (one attempt per user)
- Scoring system:
  - Total score as percentage
  - Per-question score
- Solution history:
  - Users can view their own attempts
  - Quiz authors can view all attempts on their quizzes
- UUID-based IDs to prevent enumeration attacks

---

## Tech Stack

- Python 3
- Django 4.2 (LTS)
- Django REST Framework
- PostgreSQL
- JWT Authentication (SimpleJWT)
- Pytest (for unit testing)

---

## Project Setup

1. Clone repository
git clone <repository-url>
cd Sonam-yadav

2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

3.  Upgrade pip
pip install --upgrade pip

4. Install dependencies
pip install -r requirements.txt

5. Configure environment variables
Create a .env file in the project root using .env.example as reference.

6. Create PostgreSQL database
    CREATE DATABASE quiz_db;
    CREATE USER quiz_user WITH PASSWORD 'quiz_pass';
    GRANT ALL PRIVILEGES ON DATABASE quiz_db TO quiz_user;

7. Run database migrations
    python manage.py makemigrations
    python manage.py migrate

8. Create superuser (optional)
    python manage.py createsuperuser

9. Start the development server
    python manage.py runserver
    <!-- http://127.0.0.1:8000/ -->
    


