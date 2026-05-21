# Project Report: Smart College Complaint Management System (SCCM)

## 1. Introduction
### 1.1 Project Overview
The **Smart College Complaint Management System (SCCM)** is a web-based platform designed to streamline the process of submitting, tracking, and managing student complaints within a college or university environment. The system acts as a bridge between the students and the administration, ensuring that grievances are heard and addressed systematically. 

### 1.2 Objective
The primary objective of this project is to develop a fully functional, professional-grade prototype that replaces manual, paper-based, or disorganized email-based complaint systems. It aims to provide:
- A seamless interface for students to register their issues.
- A transparent tracking mechanism via unique Tracking IDs.
- A comprehensive administrative dashboard for the college management to monitor, evaluate, and resolve complaints efficiently.

### 1.3 Scope
The system focuses on resolving core operational challenges by offering two main perspectives:
1. **Student (User) Perspective:** Easy complaint submission and status tracking.
2. **Administration Perspective:** Real-time analytics, status updates, and priority management.
*(Note: The current prototype operates without user authentication to maximize accessibility and ease of demonstration.)*

---

## 2. Technologies Used
The project is built on a robust, modern, and lightweight technology stack suitable for rapid development and scalable deployment.

### 2.1 Backend Framework
- **Language:** Python 3
- **Framework:** Flask (v3.0.3)
- **Database ORM:** Flask-SQLAlchemy (v3.1.1)
- **File Upload Handling:** Werkzeug (v3.0.3)
- **Form Handling:** Flask-WTF (v1.2.1)

### 2.2 Frontend Framework
- **Markup/Styling:** HTML5, CSS3, Bootstrap 5
- **Templating Engine:** Jinja2 (Integrated with Flask)
- **Data Visualization:** Chart.js (or similar library integrated into the dashboard)

### 2.3 Database
- **Database Management System:** SQLite (Development/Prototype phase)

---

## 3. System Architecture & Design
The project follows a modular **Model-View-Controller (MVC)** architectural pattern, organized using Flask Blueprints for better scalability and code maintainability.

### 3.1 Project Structure
- `app.py`: The application factory and entry point of the application.
- `config.py`: Configuration settings, including database URI and upload directory paths.
- `extensions.py`: Initialization of Flask extensions (e.g., SQLAlchemy).
- `models/`: Contains database schemas (e.g., `Complaint` model).
- `routes/`: Contains application logic and routing rules separated into `main.py` (User-facing) and `admin.py` (Admin-facing).
- `templates/`: Contains Jinja2 HTML templates for dynamic page rendering.
- `static/`: Contains static assets like CSS, JavaScript, and user-uploaded files.

---

## 4. Features and Modules

### 4.1 Student (User) Module
- **Dashboard/Home:** Displays quick statistics (Total, Resolved, and Pending complaints).
- **Complaint Submission:** 
  - Students can submit detailed complaints including their name, department, issue category, title, description, priority (Low/Medium/High), and contact email.
  - Supports file attachments (PNG, JPG, PDF, DOCX) to provide proof or additional context.
  - Automatically generates a unique Tracking ID (e.g., `CMP-2026-A1B2C3`) upon submission.
- **Complaint Tracking:** Students can look up their complaint using their Tracking ID to view real-time status and any remarks left by the administration.

### 4.2 Administration Module
- **Admin Dashboard:** Provides a bird's-eye view of the system's current state:
  - Metrics cards displaying Total, Pending, In Progress, Resolved, and High Priority complaints.
  - Recent complaints feed.
  - Analytical charts breaking down complaints by Category and Status.
- **Complaint Management (CRUD):**
  - View a paginated list of all submitted complaints.
  - Filter complaints by Status and Category, or search by Tracking ID, Title, or Student Name.
  - Update complaint status (e.g., Pending -> In Progress -> Resolved).
  - Add official "Admin Remarks" which become visible to the student tracking the complaint.

---

## 5. Database Schema

The core of the application relies on the `Complaint` table. Below is the schema representation:

| Field Name | Data Type | Properties | Description |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key | Unique internal database ID |
| `complaint_id` | String(20) | Unique, Not Null | System-generated tracking ID (e.g., CMP-...) |
| `student_name` | String(100)| Not Null | Name of the student submitting the issue |
| `department` | String(100)| Not Null | Student's academic department |
| `category` | String(50) | Not Null | Category of issue (e.g., Infrastructure, Academic) |
| `title` | String(200)| Not Null | Brief summary of the complaint |
| `description` | Text | Not Null | Detailed explanation of the issue |
| `priority` | String(20) | Not Null, Default: Low | Urgency level (Low, Medium, High) |
| `status` | String(20) | Not Null, Default: Pending | Current state (Pending, In Progress, Resolved) |
| `email` | String(120)| Not Null | Contact email of the student |
| `attachment_path`| String(255)| Nullable | Filename of the uploaded evidence file |
| `admin_remark` | Text | Nullable | Feedback or resolution notes from the admin |
| `created_at` | DateTime | Default: Current Time | Timestamp of submission |
| `updated_at` | DateTime | Default: Current Time | Timestamp of last status update |

---

## 6. Future Enhancements
While the current prototype serves as a fully functional demonstration, the following features can be integrated in the future for a production-ready release:
1. **User Authentication:** Implementing role-based access control (RBAC) with secure login for Students, Staff, and Super Admins.
2. **Email Notifications:** Automatic email alerts sent to students when their complaint status is updated.
3. **Database Migration:** Migrating from SQLite to a more robust relational database like PostgreSQL or MySQL for concurrent production usage.
4. **Export to CSV/PDF:** Allowing administrators to generate and download periodic reports.

## 7. Conclusion
The Smart College Complaint Management System is an efficient, user-friendly, and responsive web application built with Python and Flask. By digitizing the grievance redressal process, it promotes transparency, speeds up resolution times, and provides the college administration with valuable data analytics to improve institutional operations.
