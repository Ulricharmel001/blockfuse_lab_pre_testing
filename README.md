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


# Task 2

# Longest Substring Without Repeating Characters

A simple Python solution to find the **length of the longest substring without repeating characters** in a string.  

---

## How it works

- Looks for the **longest contiguous substring** with all unique characters.
- Uses a **dictionary** to track characters and a **sliding window** approach.


