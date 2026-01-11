# Django Learning Project  
*(Python Crash Course – Chapter 18)*

This repository contains my complete work for **Chapter 18: Getting Started with Django** from *Python Crash Course*.

The goal of this project was **not** to build a polished web application, but to deeply understand Django’s **core architecture, execution flow, and data handling model**.

---

## 🎯 Purpose of This Project

This project focuses on building **correct mental models**, not just working code.

Key objectives:

- Understand what a Django project and app really are
- Learn how Django controls execution (inversion of control)
- Understand request → response flow
- Learn how data is defined, migrated, queried, and managed
- Practice professional workflows (virtual environments, Git, clean commits)

---

## 🧠 What I Learned (Chapter 18 Outcomes)

By completing this chapter, I now understand:

### 🔹 Django Core Architecture
- Difference between a **project** (configuration & orchestration) and an **app** (features & logic)
- Purpose of core files:
  - `manage.py` — command-line entry point into Django
  - `settings.py` — global configuration contract
  - `urls.py` — declarative request routing
- Why Django provides default files instead of letting users start from scratch

### 🔹 Execution & Request Lifecycle
- How a browser request flows through:
- Why URLs are declarative and logic-free
- Why views return `HttpResponse` objects instead of printing output

### 🔹 Data Layer & ORM
- How models define data structure
- Why migrations exist and how they make changes reversible
- How Django ORM replaces raw SQL
- How to interact with data using:
- Django shell
- Views
- Django Admin

### 🔹 Django Admin
- Admin is a **developer/staff tool**, not part of the user-facing app
- Models must be explicitly registered with admin
- Admin customization exists for productivity, not UI polish
- Admin actions operate on the same database as views and ORM

### 🔹 Professional Workflow
- Use of isolated virtual environments
- Meaningful Git commits representing learning milestones
- Avoiding noisy or premature commits
- Treating commits as conceptual checkpoints, not activity logs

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
├── learning_logs/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3
├── manage.py
├── requirements.txt
└── .gitignore
