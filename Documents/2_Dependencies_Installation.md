# Manual Dependencies Installation Guide

If you prefer not to use `pip install -r requirements.txt` or want to understand what each library does, here is a step-by-step guide to installing each dependency individually.

Open your terminal or command prompt inside the project folder and run these commands one by one.

### 1. Flask
**Command:** `pip install Flask`
**Purpose:** Flask is the core web framework we use to build the application. It handles routing, HTTP requests, and the Jinja2 templating engine for rendering HTML pages.

### 2. Flask-SQLAlchemy
**Command:** `pip install Flask-SQLAlchemy`
**Purpose:** This is an extension for Flask that adds support for SQLAlchemy, allowing us to interact with the SQLite database using Python objects (Object-Relational Mapping) instead of writing raw SQL queries.

### 3. SQLAlchemy
**Command:** `pip install sqlalchemy`
**Purpose:** The core underlying database toolkit and ORM that Flask-SQLAlchemy relies on to execute queries securely and prevent SQL injection.

### 4. Flask-Login
**Command:** `pip install Flask-Login`
**Purpose:** This library provides user session management for Flask. It handles logging in, logging out, and remembering users' sessions securely over extended periods.

### 5. WTForms
**Command:** `pip install WTForms`
**Purpose:** A flexible forms validation and rendering library for Python web development. It allows us to define forms as Python classes.

### 6. Flask-WTF
**Command:** `pip install Flask-WTF`
**Purpose:** Integrates WTForms with Flask. Crucially, it provides built-in Cross-Site Request Forgery (CSRF) protection by generating and verifying secure tokens for every form submission.

### 7. Flask-Migrate
**Command:** `pip install Flask-Migrate`
**Purpose:** An extension that handles SQLAlchemy database migrations for Flask applications using Alembic. It's useful if you need to alter the database schema without losing data.

### 8. Werkzeug
**Command:** `pip install Werkzeug`
**Purpose:** A comprehensive WSGI web application library that Flask is built upon. We specifically use it for its security utilities, namely `generate_password_hash` and `check_password_hash` for encrypting user passwords, and `secure_filename()` to safely save user uploads.

### 9. Email Validator
**Command:** `pip install email-validator`
**Purpose:** Required by WTForms for checking if the email addresses provided by users during registration and login follow the correct format and are syntactically valid.
