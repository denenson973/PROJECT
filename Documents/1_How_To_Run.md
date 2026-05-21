# How to Run the Project on Your PC

Follow these steps to set up and run the Smart College Complaint Management System (SCCM) on a new computer.

## Prerequisites
1. **Python**: Ensure Python 3.8 or higher is installed on your PC. You can download it from [python.org](https://www.python.org/downloads/). 
   *Note: During installation, make sure to check the box that says **"Add Python to PATH"**.*
2. **Git Bash or Terminal**: You will need a command prompt, PowerShell, or Git Bash to run commands.

---

## Step-by-Step Execution Guide

### Step 1: Extract the Project
Extract the zip file containing this project to a designated folder on your PC (e.g., `Desktop/SCCM`).

### Step 2: Open Terminal
Navigate to the extracted folder. Right-click inside the folder and select **"Open in Terminal"** or open your Command Prompt / PowerShell and `cd` into the folder:
```bash
cd path/to/SCCM
```

### Step 3: Install Dependencies
To run the system, you must install the required Python libraries. You can do this in one command using the provided `requirements.txt` file:
```bash
pip install -r requirements.txt
```
*(If `pip` doesn't work, try `python -m pip install -r requirements.txt`)*

### Step 4: Initialize the Database
Before running the application for the first time, you need to create the database tables and set up the default Administrator account.

Run the following command:
```bash
python init_db.py
```
*Note: If you ever want to reset the database and clear all records, you can run `python reset_db.py` instead.*

This command creates a `database.db` file and creates the default admin login:
- **Admin Email:** `admin@sccm.com`
- **Admin Password:** `Admin@123`

### Step 5: Start the Server
Now you are ready to start the Flask web server. Run:
```bash
python run.py
```
You should see output indicating that the server is running on `http://127.0.0.1:5000`.

### Step 6: Access the Application
Open your web browser (Chrome, Edge, Firefox, etc.) and type the following address in the URL bar:
```
http://127.0.0.1:5000
```
You should now see the SCCM home page! You can register a new student account or log in as the administrator using the credentials from Step 4.
