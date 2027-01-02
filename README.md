<div align="center">

# 🐍 Python Mastery

**My hands-on journey of learning Python, from basics to databases and APIs.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![Status](https://img.shields.io/badge/Status-Learning%20in%20Progress-orange)

</div>

---

## 📖 About

This repository holds the practice problems, notes and mini projects I wrote while learning Python. Topics are arranged in numbered folders, so you can follow them in order. Several folders include a question file with the problem statements.

## 🗂️ Topics

| #   | Topic                                 | What's inside                                                     | Questions                            |
| --- | ------------------------------------- | ----------------------------------------------------------------- | ------------------------------------ |
| 01  | [Basics](01_basics)                   | Hello World, importing modules, data type notes                   | [Notes](01_basics/datatypes.md)      |
| 02  | [Conditionals](02_conditionals)       | 10 problems: grades, leap year, password strength and more        | [View](02_conditionals/questions.md) |
| 03  | [Loops](03_loops)                     | 10 problems: factorial, prime check, exponential backoff and more | [View](03_loops/question.md)         |
| 04  | [Iteration Tools](04_iteration_tools) | A starter script for this topic                                   | -                                    |
| 05  | [Functions](05_functions)             | `*args`, `**kwargs`, lambda, generators, recursion                | [View](05_functions/questions.md)    |
| 06  | [Scopes](06_scopes)                   | Local and global scope, closures                                  | -                                    |
| 07  | [OOP](07_oop)                         | Inheritance, encapsulation, polymorphism, properties              | [View](07_oop/questions.md)          |
| 08  | [Decorators](08_decorators)           | Timer, debug and cache decorators                                 | [View](08_decorators/questions.md)   |
| 09  | [Error Handling](09_error_handling)   | YouTube Manager using a JSON file                                 | -                                    |
| 10  | [SQLite3](10_database_sqlite3)        | YouTube Manager using SQLite                                      | -                                    |
| 11  | [APIs](11_handling_apis)              | Fetching a random user from FreeAPI                               | -                                    |
| 12  | [MongoDB](12_python_mongodb)          | YouTube Manager using MongoDB                                     | -                                    |

## 🚀 Mini Project: YouTube Manager

A command line app to **list, add, update and delete** videos. I built it three times to learn three ways of storing data.

| Version | Storage         | File                                                                       |
| ------- | --------------- | -------------------------------------------------------------------------- |
| 1       | JSON text file  | [youtube_manager.py](09_error_handling/youtube_manager.py)                 |
| 2       | SQLite database | [youtube_manager_db.py](10_database_sqlite3/youtube_manager_db.py)         |
| 3       | MongoDB Atlas   | [youtube_manager_mongodb.py](12_python_mongodb/youtube_manager_mongodb.py) |

## ⚙️ Getting Started

You need **Python 3.10 or newer** (the JSON version uses `match`).

```bash
git clone https://github.com/Rohit-Kumar000/Python-Mastery.git
cd Python-Mastery
pip install requests pymongo
```

Run any script from inside its folder:

```bash
cd 10_database_sqlite3
python youtube_manager_db.py
```

### MongoDB setup

Create a cluster on MongoDB Atlas, then replace the connection string in `youtube_manager_mongodb.py` with your own.

> ⚠️ Never commit your real username or password to GitHub.

## 🧠 What I Learned

- Core Python: data types, conditions, loops, functions and scopes
- Object oriented programming and decorators
- File handling and error handling
- CRUD operations with SQLite and MongoDB
- Working with REST APIs

## 👤 Author

**Rohit Kumar** · [@Rohit-Kumar000](https://github.com/Rohit-Kumar000)

---

<div align="center">

⭐ If this repository helps you, consider giving it a star!

</div>
