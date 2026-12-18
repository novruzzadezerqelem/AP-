
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import duckdb

app = FastAPI(
    title="Onlayn Kurs Management API",
    description="Tələbə və kursların idarə edilməsi sistemi",
    version="1.0.0"
)

# DATABASE CONNECTION
conn = duckdb.connect("database.duckdb")

conn.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name VARCHAR,
        age INTEGER,
        email VARCHAR
    )
""")

# STUDENT MODEL
class Student(BaseModel):
    name: str
    age: int
    email: str


# ANA SƏHİFƏ
@app.get("/")
def home():
    return {"message": "Onlayn Kurs API uğurla işləyir!"}


# 1. BÜTÜN TƏLƏBƏLƏRİ GÖSTƏR
@app.get("/students")
def get_students():
    result = conn.execute("""
        SELECT id, name, age, email
        FROM students
        ORDER BY id
    """).fetchall()

    return [
        {
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "email": row[3]
        }
        for row in result
    ]


# 2. YENİ TƏLƏBƏ ƏLAVƏ ET
@app.post("/students")
def add_student(student: Student):
    new_id = conn.execute("""
        SELECT COALESCE(MAX(id), 0) + 1
        FROM students
    """).fetchone()[0]

    conn.execute("""
        INSERT INTO students (id, name, age, email)
        VALUES (?, ?, ?, ?)
    """, [new_id, student.name, student.age, student.email])

    return {
        "message": "Tələbə uğurla əlavə edildi!",
        "id": new_id
    }


# 3. TƏLƏBƏ MƏLUMATLARINI YENİLƏ
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    existing = conn.execute("""
        SELECT id FROM students WHERE id = ?
    """, [student_id]).fetchone()

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Tələbə tapılmadı"
        )

    conn.execute("""
        UPDATE students
        SET name = ?, age = ?, email = ?
        WHERE id = ?
    """, [
        student.name,
        student.age,
        student.email,
        student_id
    ])

    return {"message": "Tələbə məlumatları yeniləndi!"}


# 4. TƏLƏBƏNİ SİL
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    existing = conn.execute("""
        SELECT id FROM students WHERE id = ?
    """, [student_id]).fetchone()

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Tələbə tapılmadı"
        )

    conn.execute("""
        DELETE FROM students WHERE id = ?
    """, [student_id])

    return {"message": "Tələbə uğurla silindi!"}


# 5. ADA GÖRƏ TƏLƏBƏ AXTAR
@app.get("/students/search")
def search_student(name: str):

    result = conn.execute("""
        SELECT id, name, age, email
        FROM students
        WHERE LOWER(name) LIKE LOWER(?)
        ORDER BY id
    """, [f"%{name}%"]).fetchall()

    return [
        {
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "email": row[3]
        }
        for row in result
    ]


# 6. KURSLARI GÖSTƏR
@app.get("/courses")
def get_courses():

    result = conn.execute("""
        SELECT * FROM courses
    """).fetchall()

    return [
        {
            "id": row[0],
            "title": row[1],
            "price": row[2]
        }
        for row in result
    ]
