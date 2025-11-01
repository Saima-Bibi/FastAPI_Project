from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel
# from uuid import uuid4
# from typing import List
# from models import User, Gender, Role

app = FastAPI()

# db: List[User] =[
# User(
#     id=uuid4(),
#     first_name="Saima",
#     last_name= "Khan",
#     gender=Gender.female,
#     roles = [Role.admin]
# ),
# User(
#     id=uuid4(),
#     first_name="Ayesha",
#     last_name= "Khan",
#     gender=Gender.female,
#     roles = [Role.user, Role.student]
# )
# ]

class Student(BaseModel):
    first_name: str
    last_name: str
    gender: str

class UpdateStudent(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    gender: Optional[str] = None    

students = {
    1:{
    "first_name":"Saima",
    "last_name": "Khan",
    "gender"" ":"female"
    }
}

@app.get("/")
def root():
    return {"hello":"Saima"}

@app.get("/get_student/{student_id}")
def get_student(student_id : int = Path(..., description = "Id of the student you want to view", gt=0, lt=3)):
    return students[student_id]

@app.get("/get_student_by_name")
def get_student_by_name(*,fname:Optional[str] = None, test:int):
    for student_id in students:
        if students[student_id]["first_name"] == fname:
           return students[student_id] 
    return {"Data":"student not found"}   

@app.post("/create_student/{student_id}")
def create_student(student_id: int, student:Student):
    if student_id in students:
        return {"Error":"Student already exists"}

    students[student_id] = student
    return students[student_id]        
           
@app.put("/update_student/{student_id}")
def update_student(student_id:int, student:UpdateStudent):
    if student_id not in students:
        return {"Error":"Student not found"}

    if student.first_name != None:
        students[student_id]["first_name"] = student.first_name

    if student.last_name != None:
        students[student_id]["last_name"]= student.last_name

    if student.gender != None:
        students[student_id]["gender"] = student.gender

    return students[student_id]

@app.delete("/delete_student/{student_id}") 
def delete_student(student_id:int):
    if student_id not in students:
        return {"Error":"Student not found"}      

    del students[student_id] 

    return{"messsage":"Student deleted successfully"}   