# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.



# FastAPI Course Management API

A simple FastAPI backend created as part of the React practice project.

## Features

* FastAPI backend
* GET, POST, PUT, and DELETE endpoints
* Course management
* Path parameters
* Query parameters
* Pydantic data validation
* JSON responses
* Error handling
* Swagger UI documentation

## Project Structure

```text
backend/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── data.py
│   └── __init__.py
├── .venv/
└── requirements.txt
```

## Installation

Create and activate the virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the API

From the `backend` folder:

```bash
uvicorn app.main:app --reload
```

The API runs at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## Endpoints

* `GET /` - API welcome message
* `GET /courses` - Get all courses
* `GET /courses/{course_id}` - Get a specific course
* `POST /courses` - Create a course
* `PUT /courses/{course_id}` - Update a course
* `DELETE /courses/{course_id}` - Delete a course

Course data is stored temporarily using a Python list. No database is used.


