# Task Manager API

A simple Django backend to manage tasks. Supports listing, viewing, creating,
and updating tasks via JSON.  

## Endpoints

- `GET /` – List all tasks  
- `GET /<id>/` – View task by ID  
- `POST /create/` – Create a new task  
- `POST /<id>/update/` – Update a task  

Invalid HTTP methods return:  
```json
{"error": "Invalid HTTP method"}

