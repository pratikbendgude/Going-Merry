#!/usr/bin/env python3

from fastapi import FastAPI

app = FastAPI()

data = [
  {
    "id": 1,
    "title": "Complete FastAPI tutorial",
    "description": "Learn routing, dependencies and request validation",
    "priority": "high",
    "status": "pending",
    "created_at": "2026-12-06T10:00:00",
    "due_date": "2026-12-10"
  },
  {
    "id": 2,
    "title": "Revise SQL joins",
    "description": "Practise INNER JOIN, LEFT JOIN and subqueries",
    "priority": "medium",
    "status": "in_progress",
    "created_at": "2026-12-06T11:30:00",
    "due_date": "2026-12-08"
  },
  {
    "id": 3,
    "title": "Complete LeetCode problems",
    "description": "Solve two array problems and one string problem",
    "priority": "high",
    "status": "completed",
    "created_at": "2026-12-05T09:00:00",
    "due_date": "2026-12-06"
  },
  {
    "id": 4,
    "title": "Read a technical article",
    "description": "Explore Docker fundamentals",
    "priority": "low",
    "status": "pending",
    "created_at": "2026-12-06T14:00:00",
    "due_date": "2026-12-09"
  },
  {
    "id": 5,
    "title": "Prepare hackathon project",
    "description": "Discuss backend architecture and API requirements with teammates",
    "priority": "high",
    "status": "in_progress",
    "created_at": "2026-12-04T16:00:00",
    "due_date": "2026-12-12"
  }
]

@app.get("/")
def home():
    return {"message":"Hello World"}

@app.get("/tasks/list")
def todolist():
    return data

@app.get("/tasks/{task_id}")
def status(task_id: int):
    result = [i for i in data if i["id"] == task_id]
    return result

@app.get("/tasks/priority/{priority_level}")
def priority(priority_level: str):
    result = [i for i in data if i["priority"] == priority_level]
    return result

@app.get("/tasks/status/{status}")
def status(status: str):
    result = [i for i in data if i["status"] == status]
    return result