
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    course: str
    marks: float = Field(ge=0, le=100)

students = {}

@app.post("/students")
def add_student(student: Student):
    if student.id in students:
        raise HTTPException(status_code=409, detail="Student already exists")

    students[student.id] = student
    return student

@app.get("/students")
def get_students(course: str = None):
    result = list(students.values())

    if course:
        result = [s for s in result if s.course.lower() == course.lower()]

    return result

@app.get("/students/{id}")
def get_student(id: int):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[id]

@app.put("/students/{id}")
def update_student(id: int, student: Student):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.id != id:
        raise HTTPException(status_code=400, detail="ID mismatch")

    students[id] = student
    return student

@app.delete("/students/{id}")
def delete_student(id: int):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    del students[id]
    return {"message": "Student deleted successfully"}

@app.get("/health")
def health():
    return {"status": "ok"}
