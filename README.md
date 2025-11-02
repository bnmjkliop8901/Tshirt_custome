# Customic Task

Customic Task is a Django-based backend service for generating custom T-shirt mockups. Users can submit text, font, and color preferences, and receive mockup images asynchronously via Celery and Redis. The project supports JWT authentication, Docker deployment, and automated testing with Pytest.

---

# Features

- Generate T-shirt mockups with custom text, font, and shirt colors
- Asynchronous processing using Celery and Redis
- JWT-based authentication
- RESTful API built with Django REST Framework
- Dockerized for easy deployment
- Pytest integration for automated testing

---

# Tech Stack

- **Backend** : Django, Django REST Framework
- **Async Tasks** : Celery + Redis
- **Auth** : JWT (via `djangorestframework-simplejwt`)
- **Testing** : Pytest, pytest-django
- **Deployment** : Docker, Gunicorn

---

## Installation

```bash
git clone https://github.com/your-username/customic-task.git
cd customic-task

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver


##  Running with Docker

Make sure Docker and Docker Compose are installed.

sudo docker compose up --build


##  Running Tests

python -m pytest
