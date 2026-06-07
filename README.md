# Healthcare Backend API

## Overview

A healthcare backend built using Django, Django REST Framework, PostgreSQL, and JWT Authentication.

Features:

* User Registration
* User Login with JWT
* Patient Management CRUD APIs
* Doctor Management CRUD APIs
* Patient-Doctor Mapping APIs
* PostgreSQL Database
* Environment Variable Configuration

---

## Tech Stack

* Python
* Django
* Django REST Framework
* PostgreSQL
* SimpleJWT

---

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd healthcare_backend
```

### Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
SECRET_KEY=your_secret_key

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### Run Migrations

```bash
python manage.py migrate
```

### Start Server

```bash
python manage.py runserver
```

---

## Authentication APIs

### Register User

POST `/api/auth/register/`

Sample Request:

```json
{
    "first_name": "Shivam",
    "email": "shivam@gmail.com",
    "password": "test12345"
}
```

---

### Login User

POST `/api/auth/login/`

Sample Request:

```json
{
    "username": "shivam@gmail.com",
    "password": "test12345"
}
```

---

## Patient APIs

POST `/api/patients/`

GET `/api/patients/`

GET `/api/patients/<id>/`

PUT `/api/patients/<id>/`

DELETE `/api/patients/<id>/`

---

## Doctor APIs

POST `/api/doctors/`

GET `/api/doctors/`

GET `/api/doctors/<id>/`

PUT `/api/doctors/<id>/`

DELETE `/api/doctors/<id>/`

---

## Mapping APIs

POST `/api/mappings/`

GET `/api/mappings/`

GET `/api/mappings/patient/<patient_id>/`

DELETE `/api/mappings/<id>/`

---

## Authentication

All protected endpoints require:

```text
Authorization: Bearer <JWT_ACCESS_TOKEN>
```
