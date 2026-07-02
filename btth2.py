from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

app = FastAPI()
# get
@app.get("/students")
def get_students():
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }

# post

class Students(BaseModel):
    id: int = Field(..., gt = 0),
    code: str = Field(...),
    name: str = Field(...),
    email: EmailStr = Field(...),
    age: int = Field(..., gt = 0)


@app.post("/students")
def add_student(student: Students):
    for value in students:
        if student.id ==  value["id"]:
            return {
                "message": "Sinh viên đã tồn tại"
            }
        
    students.append(student.model_dump())
    return {
        "message": "Thêm sinh viên thành công",
        "data": students
    }

# get
@app.get("/students/{student_id}")
def student_detail(student_id):
    result = [
        value
        for value in students
        if value["id"] == student_id
    ]
    if not result:
        return {"message": "Student not found."}
    return result

@app.put("/students/{student_id}")
def update_student(student_id, student: Students):
    for value in students:
        if value["id"] == student_id:
            value.update(student.model_dump())
            return {
                "message": "Cập nhật sinh viên thành công",
                "data": value
            }
    return {
        "message": "Student not found."
    }

@app.delete("/students/{student_id}")
def del_student(student_id):
    for index, value in enumerate(students):
        if value["id"] == student_id:
            data = students.pop(index)
            return {
                "message": "Xóa sinh viên thành công",
                "data": data
            }
    return {
        "message": "Student not found."
    }

"""
Mở rộng API: GET /students?keyword=nguyen&min_age=18&max_age=22

Yêu cầu:

keyword: tìm theo name, code hoặc email.
min_age: lọc học viên có tuổi từ mức này trở lên.
max_age: lọc học viên có tuổi nhỏ hơn hoặc bằng mức này.
Có thể truyền một hoặc nhiều query param cùng lúc.
"""
@app.get("/students/search")
def search_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = students 

    if keyword:
        result = [
            value
            for value in result
            if keyword.lower() in value["name"].lower() or keyword.lower() in value["code"].lower() or keyword.lower() in value["email"].lower()
        ]

    if min_age is not None:
        result = [
            value
            for value in result
            if value["fee"] >= min_age
        ]

    if max_age is not None:
        result = [
            value
            for value in result
            if value["fee"] <= max_age
        ]

    if not result:
        return {"message": "Không tìm thấy sinh viên phù hợp."}

    return {
        "message": "Tìm thấy sinh viên.",
        "data": result
    }
