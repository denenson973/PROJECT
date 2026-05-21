# Software Architecture Explanation
## Smart College Complaint Management System (SCCM)

---

### 1. Architectural Overview

The Smart College Complaint Management System (SCCM) is engineered as a monolithic web application built on the **Python Flask framework**. The architecture strictly follows the **Model-View-Controller (MVC)** design paradigm, logically separating the application’s concerns to ensure modularity, maintainability, and scalability. 

The system acts as a centralized communication bridge between the student body and the college administration, featuring distinct functional boundaries separated by Role-Based Access Control (RBAC).

---

### 2. The Three-Tier Architecture

The software operates within a standard three-tier web architecture:

#### A. The Presentation Tier (Client-Side)
The user interface is completely decoupled from business logic. It relies on **Bootstrap 5**, **Vanilla CSS3**, and **HTML5**.
* **Jinja2 Templating Engine:** The backend generates dynamic views by injecting context dictionaries into Jinja2 templates. This allows for conditional rendering (e.g., showing the Admin Navbar only if `current_user.role == 'admin'`).
* **Client-Side Validation:** Basic HTML5 constraints (like `required` and `type="email"`) reduce unnecessary network latency by catching malformed inputs before they reach the server.
* **Dynamic Visualization:** The frontend incorporates `Chart.js` for administrative analytics, converting raw server data into interactive DOM canvas elements.

#### B. The Application Tier (Server-Side)
The backend logic is driven by **Flask** and structured using **Flask Blueprints**. This tier acts as the Controller in the MVC pattern.
* **Application Factory:** The application utilizes the Factory Pattern (`create_app()` in `app/__init__.py`). This encapsulates the configuration, database initialization, and extension registration, promoting a clean global namespace and enabling efficient unit testing.
* **Routing & Middleware:** Blueprints (`auth`, `student`, `admin`) intercept HTTP requests. Middleware is implemented via Python decorators (`@login_required`, `@admin_required`) which execute prior to the route logic. This guarantees that access control is evaluated at the highest level of the execution stack.
* **Form Processing & CSRF:** The application integrates **Flask-WTF**. Every POST request requires a valid CSRF token, ensuring that state-changing requests cannot be forged by malicious third-party sites.

#### C. The Data Tier (Database)
Data persistence is managed via an **SQLite** relational database, accessed entirely through the **SQLAlchemy Object-Relational Mapper (ORM)**.
* **ORM Abstraction:** The ORM abstracts away SQL syntax, allowing developers to interact with the database using Python classes (`User`, `Complaint`). This completely eliminates the risk of SQL injection vulnerabilities, as the ORM automatically parameterizes all queries.
* **Schema Design:** The schema is highly normalized. A one-to-many relationship links the `Users` table to the `Complaints` table via a Foreign Key (`user_id`). 
* **Migration Tracking:** **Flask-Migrate** (powered by Alembic) handles database schema changes. This allows the schema to evolve iteratively without requiring destructive drops of the database.

---

### 3. Security Architecture

Security is built into the architecture from the ground up:
1. **Cryptographic Identity Management:** The system never stores plain-text passwords. It utilizes `Werkzeug.security` to apply PBKDF2 hashing with a SHA-256 algorithm and a unique salt per user. 
2. **Session Management:** `Flask-Login` manages HTTP sessions. It utilizes cryptographically signed cookies to store the session ID, preventing cookie tampering.
3. **File System Sandboxing:** To mitigate Local File Inclusion (LFI) and remote code execution, uploaded complaint attachments are strictly validated by extension. The `secure_filename()` utility strips directory traversal characters, and files are renamed using UUIDs before being saved outside the executable path.
4. **Predictability Mitigation:** Complaints are tracked using 8-character UUID substrings instead of sequential integers, protecting the system against URL-guessing data scraping.

---

### 4. Scalability and Future-Proofing

While currently operating on SQLite for development and demonstration purposes, the ORM architecture allows the Data Tier to be swapped to a robust enterprise database (like PostgreSQL or MySQL) merely by changing the `SQLALCHEMY_DATABASE_URI` configuration string, requiring zero changes to the underlying business logic. Furthermore, the blueprint-based segregation of modules prepares the monolithic structure for an eventual transition into microservices should the platform load require it.
