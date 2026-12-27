
from fastapi import FastAPI

app = FastAPI(
    title="Student Management API",
    description="A REST API to manage student records",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API",
        "status": "Running"
    }

@app.get("/about")
def about():
    return {
        "project": "Student Management API",
        "technology": "Python and FastAPI"
    }
