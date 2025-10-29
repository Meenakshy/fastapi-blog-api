# FastAPI Playground

A hands-on project to explore the core and advanced features of **FastAPI** — including CRUD operations, authentication, dependency injection, and more.  
This repository serves as a sandbox for learning and experimenting with FastAPI while building a fully functional Blog API.

---

## Features

- Create, Read, Update, Delete (CRUD) blog posts  
- JWT Authentication & User Registration/Login  
- Dependency Injection  
- Pydantic Models for request/response validation  
- SQLAlchemy ORM integration  
- FastAPI TestClient for API testing  
- Interactive API Docs via Swagger UI & ReDoc  

---

## Tech Stack

- **Python 3.10+**  
- **FastAPI**  
- **Uvicorn** (for ASGI server)  
- **SQLAlchemy**  
- **PostgreSQL** / SQLite (for development)  
- **JWT (PyJWT / python-jose)**  

---

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/fastapi-playground.git
   cd fastapi-playground
2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
4. **Run App**
   ```bash
   uvicorn main:app --reload
5. **Open your browser**
   Swagger Docs → http://localhost:8000/docs
   ReDoc → http://localhost:8000/redoc


