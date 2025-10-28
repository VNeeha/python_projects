# 💰 Finance Tracker CLI

A **command-line finance tracker** application built entirely with Python.  
It allows users to sign up, log in, add income or expense transactions, and view financial summaries — all from the terminal.

This project demonstrates fundamental Python concepts including **OOP, file handling, JSON data storage, exception handling, decorators, and modular project structure**.

---

## 🧭 Features

### 👤 User Management

- **Sign Up**: Create a new user with username and password.
- **Login**: Validate credentials and access your account.
- **Logout / Exit**: Safely save all data and exit the application.

### 💸 Transaction Handling

- **Add Transaction**

  - Input amount, type (`income` or `expense`), and category (e.g., `job`, `food`).
  - The backend automatically updates the user’s total savings and category-wise spending or income.

- **View Finance Report**
  - Displays total savings.
  - Lists all income/expense categories with corresponding values.

---

## 🧱 Project Structure

```
finance_tracker_CLI/
│
├── main.py                 # Entry point of the application (CLI menu)
│
├──finance_tracker
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py             # User class: handles user attributes and JSON interactions
│   │
│   ├── actions/
│   │   ├── __init__.py
│   │   ├── user_actions.py     # Handles signup, login, and user-related actions
│   │   └── transaction_actions.py # Handles add transaction & report generation
│   │
│   ├── data/
│   │   └── user_data.json      # Stores all users' data persistently in JSON format
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── path_utils.py       # Contains base directory and helper path functions
│
└── README.md               # This file
```

---

## ⚙️ How It Works

### 🪄 1. Run the Application

```bash
python main.py
```

### 📜 2. Choose an Option

When started, you’ll see:

```
Press:
1: Sign Up
2: Login
3: Exit
```

### 👤 3. Sign Up

You’ll be asked to create a username and password.  
A new user profile will be stored in `finance_tracker/data/user_data.json` as a dictionary.

### 🔐 4. Login

Enter your credentials to access your account.  
If validated, you’ll get the following options:

```
1: Add Transaction
2: Get Financial Report
3: Logout
4: Exit
```

### 💸 5. Add Transaction

- Enter **amount**, **type** (`income` or `expense`), and **category**.
- Automatically updates:
  - `total_savings`
  - `categories` (dictionary: category → total value)

### 📊 6. Get Financial Report

Displays:

```
Total Savings: XXXX
Category Breakdown:
  food: 200
  job: 5000
  travel: 300
```

### 🚪 7. Logout or Exit

Logs out safely and saves all data back to the JSON file.

---

## 🧰 Concepts Demonstrated

| Concept                                          | Used For                                            |
| ------------------------------------------------ | --------------------------------------------------- |
| **Classes & OOP**                                | User model and encapsulation of data                |
| **Decorators (`@classmethod`, `@staticmethod`)** | Utility functions and data persistence              |
| **Special Methods (`__str__`)**                  | User-friendly object representation                 |
| **Try-Except Blocks**                            | Safe handling of invalid inputs and file operations |
| **JSON File Handling**                           | Persistent data storage and retrieval               |
| **Packages & Modules**                           | Organized project structure and imports             |
| **Command Line Interface (CLI)**                 | User interaction through text menus                 |

---

## 🗂️ Data Structure Example

Example entry in `data/user_data.json`:

```json
[
  {
    "username": "neeharika",
    "password": "1234",
    "total_savings": 4700,
    "categories": {
      "job": 5000,
      "food": 200,
      "travel": 100
    }
  }
]
```

---

## 🚀 Run the App

### 🖥️ Requirements

- Python 3.9+
- No external libraries (uses only built-in modules)

### ▶️ Run

```bash
python main.py
```

---

## 🧠 Future Improvements

- Add password hashing for better security
- Add date-based transaction tracking
- Export financial report to CSV or PDF
- Add visualization using `matplotlib`

---

## 🪄 Author

**Neeharika Vinaya**  
_Python & AI Enthusiast | Learning Fullstack + Machine Learning_

---

## 🏁 Summary

This CLI-based Finance Tracker is a beginner-friendly yet structured Python project that showcases practical use of:

- **OOP concepts**
- **Exception handling**
- **File I/O and JSON**
- **Project modularization**

It serves as a strong foundational project before moving on to **data analysis, machine learning, and AI** applications.
