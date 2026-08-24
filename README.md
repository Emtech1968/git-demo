# git-demo â€” Todo API

A minimal Flask To-Do REST API used as the playground codebase for the
Sprint Board Coding Conductor agentic AI demo.

## Setup

pip install -r requirements.txt
pytest test_app.py -v

## Existing Endpoints

| Method | Route         | Description              |
|--------|---------------|--------------------------|
| GET    | /todos        | Return all todos         |
| POST   | /todos        | Create a new todo        |
| GET    | /todos/<id>   | Return a single todo     |
