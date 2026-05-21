# Application Data Flow and Architecture

This document explains the internal architecture of the Smart College Complaint Management System (SCCM) and how data flows through the application.

## 1. Architectural Pattern: Flask Blueprints (Modular MVC)

The application uses an architecture inspired by Model-View-Controller (MVC) and is organized using **Flask Blueprints**. Blueprints allow us to split the app into distinct, manageable components rather than keeping all code in one giant file.

### Modules:
- **`app/models` (The Models):** Defines the database structure (`User`, `Complaint`, `Notification`, `ActivityLog`).
- **`app/templates` (The Views):** Contains all the HTML/Jinja2 files that render the user interface.
- **Controllers (Blueprints):**
  - `app/auth`: Manages login, registration, and logout logic.
  - `app/student`: Manages the student dashboard, complaint submission, and tracking.
  - `app/admin`: Manages the admin dashboard, complaint resolution, and user management.
  - `app/main`: Handles public-facing routes (Home page).

---

## 2. Database Schema Relationships

The system uses SQLite (via SQLAlchemy ORM). The primary relationship is between **Users** and **Complaints**:

- **One-to-Many Relationship:** One `User` can submit multiple `Complaint`s. 
- In the `complaints` table, the `user_id` acts as a Foreign Key linking back to the `users` table.

---

## 3. Data Flow: Submitting a Complaint

Here is the step-by-step data flow when a student submits a complaint:

1. **Client Request (UI):** The student navigates to `/student/submit-complaint` and fills out the HTML form.
2. **Form Submission (POST):** The user clicks submit. The browser sends an HTTP POST request containing the form data (Title, Category, Priority, Description, File Attachment) and a hidden CSRF token to the server.
3. **Route Interception (Backend):** The `@bp.route('/submit-complaint')` in `app/student/routes.py` receives the request.
4. **Validation (Flask-WTF):** The `ComplaintForm` validates the inputs (e.g., checking minimum text lengths, verifying the CSRF token, and checking file extensions).
5. **File Processing (Security Utility):** If a file is attached, `app/utils/security.py` parses the filename, sanitizes it using `secure_filename()`, prepends a random UUID to prevent overwriting, and saves it to the `uploads/` directory.
6. **Database Insertion (SQLAlchemy):** A new `Complaint` Python object is created and mapped to the current logged-in user (`current_user`). It is added to the `db.session` and committed to the SQLite database.
7. **Response:** A flash message ("Your complaint has been submitted") is generated, and the server redirects the user back to their dashboard with an HTTP 302 response.

---

## 4. Security and Access Control Flow

The system employs strict Role-Based Access Control (RBAC):

1. **Authentication:** When a user logs in, `Flask-Login` creates a secure session cookie in their browser.
2. **Authorization Decorators:** 
   - Routes in `app/admin` are protected by `@admin_required`.
   - Routes in `app/student` are protected by `@student_required`.
3. **Execution:** Before executing a route's code, the decorator checks the user's role from the database. If a student tries to access an admin URL (e.g., `/admin/dashboard`), the decorator intercepts the request, blocks access, flashes an error, and redirects them safely away.

---

## 5. Dashboard Analytics Flow

For the Admin Dashboard (`/admin/dashboard`):
1. **Querying:** The backend queries the database for aggregate statistics (e.g., `Complaint.query.filter_by(status='Resolved').count()`).
2. **Rendering:** These numbers are passed to `dashboard.html` via Jinja2 variables.
3. **Visualization:** The variables are injected directly into a Javascript block powering **Chart.js**, which renders the dynamic Pie/Doughnut charts on the client's screen.
