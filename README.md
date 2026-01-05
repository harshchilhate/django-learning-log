# Django Learning Project (Python Crash Course – Chapter 18)

This repository contains my work from **Chapter 18 (Getting Started with Django)** of *Python Crash Course*.  

This project is being built, with clear conceptual checkpoints and meaningful Git commits.

---

## 🎯 Purpose of This Project

The focus of this tutorial project is to:

- Understand what a Django project actually is
- Learn how Django structures configuration and execution
- Build a correct mental model of how Django runs, not just follow steps
- Practice professional workflows (virtual environments, Git, requirements, clean commits)

---

## 🧠 What I’ve Learned So Far

At this stage, I understand:

- How to create and isolate a Python virtual environment
- How Django is installed and verified inside a project-specific environment
- The role of core Django project files:
  - `manage.py` as the command-line interface to Django
  - `settings.py` as the global configuration contract
  - `urls.py` as the request routing mechanism
- How Django follows **inversion of control**, where the framework calls user code

---

## 🗂️ Project Structure

```text
.
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── .gitignore
