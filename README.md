# 💰 ExpenZo-Py — Student Expense Tracker (Python Edition)

> A simple and beginner-friendly command-line application for students to manage their income and expenses, built with Python and JSON storage.

## 📌 About the Project

**ExpenZo-Py** is the Python version of [ExpenZo](https://github.com/rana-tarafdar/ExpenZo), our web-based expense tracker built with HTML, CSS, and Vanilla JavaScript.

It is developed as a **Project-Based Learning (PBL)** project. It solves the same problem as the original: helping students keep track of their **income, expenses, available balance, and spending patterns** in one place—this time as an interactive terminal application using Python's standard library.

Building the same idea in two languages helps us compare how the same logic (CRUD, calculations, validation, data storage) is written in JavaScript and in Python.

---

## 🎯 Objectives

- Track personal income and expenses.
- Calculate the available balance.
- Organize expenses into categories and payment methods.
- Maintain persistent transaction records in JSON.
- Provide useful spending information through analytics and exports.
- Learn practical Python development and CLI programming.
- Compare the Python implementation with the JavaScript version.
- Learn how to work collaboratively using Git and GitHub.

---

## 👨‍🎓 Target Users

The primary target users are **students** who want a simple way to manage their day-to-day finances directly from the terminal, without needing a browser or internet connection.

---

## ✨ Features

### 🔐 User Access
- Access menu with **Login**, **Register**, and **Exit**.
- Stores user accounts in `users.json` (`username`, SHA-256 `password_hash`, and `created_at`).
- Validates credentials (`username >= 2` characters, `password >= 4` characters, up to 3 login attempts).
- Does **not** remember active sessions after closing—login is required on every startup.

### 💰 Income Management
- Add income with source, amount (`₹`), and date (`YYYY-MM-DD`, defaults to today).
- View all income records.
- Edit existing income records (keep current values by pressing Enter).
- Delete income records.

### 💸 Expense Management
- Add expenses with title, category (`Food`, `Travel`, `Books`, `Entertainment`, `Utilities`, `Other`, or custom), payment method (`Cash`, `UPI`, `Card`, `Bank Transfer`, `Other`, or custom), amount (`₹`), date (`YYYY-MM-DD`), and optional description.
- View all expense records.
- Edit existing expense records.
- Delete expense records.

### 🏠 Dashboard
- Total income, total expenses, and available balance (`Total Income - Total Expenses`).
- Displays the 5 most recent transactions across income and expenses.

### 📊 Analytics & Reports
- Income vs. expenses summary with net balance and spent ratio (`%` of income).
- Category-wise spending sorted from highest to lowest.
- Monthly (`YYYY-MM`) income and expenses summary.

### 💾 Data Management & Export
- Stores data locally in UTF-8 JSON files (`users.json`, `income.json`, `expenses.json`).
- Export all income and expense records to **JSON** (`expenzo_export.json`) or **CSV** (`expenzo_export.csv`).
- Clears and redraws the terminal screen cleanly after every menu choice.

---

## 🛠️ Technologies

- **Python 3** — Application logic
- **JSON** — Local data storage
- **CSV** — Data export
- **Git & GitHub** — Version control and team collaboration

---

## 📁 Project Structure

```
ExpenZo-Py/
│
├── Expense_Tracker.py       # Main CLI application
├── expenses.json            # Stored expense records
└── README.md                # Project documentation
```

---

## ▶️ How to Run

1. Install Python 3.9 or above (no external packages required).
2. Clone the repository:
   ```bash
   git clone https://github.com/rana-tarafdar/ExpenZo-Py.git
   cd ExpenZo-Py
   ```
3. Run the application:
   ```bash
   python Expense_Tracker.py
   ```
4. First-time users can select **Register (`2`)** to create an account, then **Login (`1`)** to access the tracker.

---

## 🔄 ExpenZo (JavaScript) vs ExpenZo-Py (Python)

| Aspect | ExpenZo (JavaScript) | ExpenZo-Py (Python) |
| ------ | -------------------- | ------------------- |
| Type | Web application | CLI desktop application |
| Interface | HTML + CSS | Python Terminal / CLI |
| Logic | Vanilla JavaScript | Python |
| Data storage | Browser LocalStorage | Local JSON files (`users.json`, `income.json`, `expenses.json`) |
| Reports & Export | Browser-based visuals | Terminal Analytics + JSON/CSV Export |
| Runs on | Any web browser | Any system with Python 3 |

---

## 👥 Team

| Member            | Role        |
| ----------------- | ----------- |
| **Rana Tarafdar** | Team Leader |
| **Rajdeep**       | Team Member |
| **Taukir**        | Team Member |
| **Akanshu**       | Team Member |
| **Abhradeep**     | Team Member |

### GitHub Profiles

- [Rana Tarafdar](https://github.com/rana-tarafdar)
- [Rajdeep](https://github.com/rajdeepbanerjeesp-star)
- [Taukir](https://github.com/taukir666sabri)
- [Akanshu](https://github.com/akanshumallick2007-hash)
- [Abhradeep](https://github.com/Abhradeep1711)

---

## 🌱 Learning Goals

Through this project, the team aims to gain practical experience in:

- Python fundamentals
- Functions, modules, and project structure
- Lists, dictionaries, and JSON/CSV handling
- File handling and UTF-8 console support
- Password hashing (`hashlib`) and input validation
- CRUD operations
- Data calculations and terminal reporting
- Git and GitHub
- Team-based software development

---

## 🚧 Project Status

**Active CLI Version Implemented.**

The core CLI application (`Expense_Tracker.py`) is complete with JSON-backed user registration/login, income & expense CRUD, dashboard, analytics, and JSON/CSV export.

---

## 📚 Project Type

**Project-Based Learning (PBL)**

This project is created for educational purposes to develop practical programming and teamwork skills.

---

## 📄 License

This project is developed for educational purposes.
