# 🎓 Student Registration Flask App — Project 3

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?logo=flask)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)
![AWS EC2](https://img.shields.io/badge/AWS-EC2-yellow?logo=amazon-aws)
![GitHub](https://img.shields.io/badge/GitHub-rbhusare829-black?logo=github)

---

## 📌 Project Overview

Flask-based Student Registration Web Application that allows users to register students by submitting their details via a web form. Data is stored in a MySQL database with full CRUD operations (Create, Read, Update, Delete).

> **Live URL:** http://13.233.107.200:5000  
> **GitHub:** https://github.com/rbhusare829/stud-reg-flask-app

---

## 🛠️ Technology Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3 (Custom) |
| Backend | Python 3.14, Flask 3.0 |
| Database | MySQL 8.0 |
| Version Control | Git & GitHub |
| Deployment | AWS EC2 (t2.micro - Mumbai Region) |

---

## 📸 Screenshots

### 1. Student Registration Form
![Registration Form](screenshots/screenshot_form.png)

---

### 2. Registered Students List
![Students List](screenshots/screenshot_students.png)

---

### 3. Edit Student Record
![Edit Student](screenshots/screenshot_edit.png)

---

### 4. AWS EC2 Instance (Running)
![EC2 Instance](screenshots/screenshot_ec2.png)

---

### 5. EC2 Dashboard Details
![EC2 Details](screenshots/screenshot_ec2_2.png)

---

## 📁 Project Structure

```
stud-reg-flask-app/
├── app.py                  ← Main Flask application
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
├── screenshots/            ← Application screenshots
│   ├── screenshot_form.png
│   ├── screenshot_students.png
│   ├── screenshot_edit.png
│   ├── screenshot_ec2.png
│   └── screenshot_ec2_2.png
├── templates/
│   ├── index.html          ← Registration Form
│   ├── students.html       ← View All Students
│   └── edit.html           ← Edit Student Record
└── static/
    └── style.css           ← All CSS styles
```

---

## ⚙️ Setup Instructions

### Step 1: Clone the Repository
```bash
git clone https://github.com/rbhusare829/stud-reg-flask-app.git
cd stud-reg-flask-app
```

### Step 2: Install Python Dependencies
```bash
python -m pip install -r requirements.txt
```

### Step 3: Configure Database Password
`app.py` file madhe ha section edit kara:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',
    'database': 'student_db'
}
```

### Step 4: Run the Application
```bash
python app.py
```
Browser madhe open kara: **http://localhost:5000**

---

## 🚀 EC2 Deployment Steps

```bash
# 1. Connect to EC2
ssh -i "flask-key.pem" ubuntu@13.233.107.200

# 2. Install dependencies
sudo apt update
sudo apt install python3-pip python3-venv mysql-server -y

# 3. Clone project
git clone https://github.com/rbhusare829/stud-reg-flask-app.git
cd stud-reg-flask-app

# 4. Virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Run app
python app.py
```

---

## ✨ Features

- ✅ Student Registration Form (Name, Email, Phone, Course, Address)
- ✅ Client-side + Server-side Validation
- ✅ MySQL Database Storage
- ✅ View All Registered Students (Table format)
- ✅ Edit Student Records
- ✅ Delete Student Records
- ✅ Success/Failure Flash Messages
- ✅ Responsive Design
- ✅ Deployed on AWS EC2

---

## 🗂️ Major Components Explanation

### `app.py`
Main Flask application with 5 routes:
- `GET /` — Registration form display
- `POST /register` — Save student data to MySQL
- `GET /students` — View all registered students
- `GET/POST /edit/<id>` — Edit student record
- `GET /delete/<id>` — Delete student record

### `templates/index.html`
Registration form with 5 input fields and JavaScript client-side validation.

### `templates/students.html`
Tabular display of all registered students with Edit and Delete action buttons.

### `templates/edit.html`
Pre-filled form to update existing student information.

### `static/style.css`
Purple gradient theme with responsive navbar, cards, table, and buttons.

---

## 👨‍💻 Author

**Rohit Bhusare** | BCA Student  
- GitHub: [@rbhusare829](https://github.com/rbhusare829)  
- Email: rbhusare829@gmail.com

---

*Flask Project 3 — Student Registration Web Application*
# stud-reg-flask-app-with-screenshots-
