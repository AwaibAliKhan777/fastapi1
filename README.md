# 📝 Notes API (FastAPI Project)

## 🚀 Overview

This is a simple **Notes API** built using FastAPI.
It allows users to perform basic CRUD operations (Create, Read, Update, Delete) on notes.

This project is designed to understand core backend concepts like API development, request handling, validation, and error handling.

---

## ⚙️ Tech Stack

* Python
* FastAPI
* Uvicorn
* Pydantic

---

## 📌 Features

* Create a note
* Get all notes
* Update a note
* Delete a note
* Input validation using Pydantic
* Error handling using HTTPException
* Interactive API testing using Swagger UI

---

## 📂 Project Structure

```
notes_api/
│── main.py
```

---

## ▶️ How to Run the Project

### 1. Install dependencies

```
pip install fastapi uvicorn
```

### 2. Run server

```
python -m uvicorn main:app --reload
```

### 3. Open in browser

* API: http://127.0.0.1:8000
* Swagger Docs: http://127.0.0.1:8000/docs

---

## 🔗 API Endpoints

### 🟢 Create Note

* **POST** `/notes/`

Example Request:

```
{
  "title": "Study",
  "content": "Learn FastAPI"
}
```

---

### 🔵 Get Notes

* **GET** `/notes/`

---

### 🟡 Update Note

* **PUT** `/notes/{index}`

---

### 🔴 Delete Note

* **DELETE** `/notes/{index}`

---

## 🧠 Key Concepts Learned

* FastAPI application structure
* Routing (GET, POST, PUT, DELETE)
* Request body handling
* Data validation using Pydantic
* Error handling using HTTPException
* In-memory data storage

---

## ⚠️ Limitations

* Data is stored in memory (list)
* Data will be lost when the server restarts
* No authentication or database integration

---

## 🚀 Future Improvements

* Add database (PostgreSQL / SQLite)
* Implement authentication (JWT)
* Add user-specific notes
* Improve API structure

---

## 👨‍💻 Author

Developed as a beginner FastAPI project for learning backend development.
