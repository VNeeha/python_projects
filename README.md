# 🐍 Python Projects

This repository contains a collection of Python-based projects and experiments — ranging from beginner-level scripts to data analysis tools and automation utilities.  
Each project is organized independently with its own dependencies and structure for modular, clean development.

---

## 📁 Folder Structure
```
python_projects/
│
├── environment.yml        # Conda environment specification
├── env/                   # Local Conda/virtual environment (optional)
├── finance_tracker_CLI/       # Example project folder
│   ├── main.py
│   └── README.md
│
├── another_project/
│   ├── app.py
│   └── README.md
│
└── README.md              # This file
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/VNeeha/python_projects.git
cd python_projects
```

### 2. Create a Conda environment
Using the included `environment.yml` file:
```bash
conda env create -f environment.yml
```

Or to create it inside the current folder:
```bash
conda env create --prefix ./env
```

### 3. Activate the environment
```bash
conda activate python_projects_env
```
(or `conda activate ./env` if you used the prefix version)

### 4. Run any project
```bash
cd finance_tracker_CLI
python main.py
```

---

## 🧰 Base Dependencies

The shared environment includes commonly used packages:

- **Python 3.12**
- `numpy`
- `pandas`
- `matplotlib`
- `requests`
- `rich`
- `typer`
- `black`
- `flake8`

---

## 🧪 Best Practices

- Keep each project in its own folder under `python_projects/`.
- Use separate virtual environments if dependency versions differ.
- Format your code with **Black** and check linting with **Flake8**.
- Maintain a small `README.md` inside each project folder with usage instructions.

---

## 🎯 Purpose

This repository serves as a central workspace for:

- Building and maintaining personal Python projects.
- Creating a professional project portfolio .

---

> ✨ *Consistent structure. Clean code. Focused learning.*
