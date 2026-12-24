from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel
from bson import ObjectId

class Student(BaseModel):
    name: str 
    email: str 
    course : str 

class StudentUpdate(BaseModel):
    name: str | None =  None 
    email: str | None =  None 
    course: str | None =  None 
    


client = MongoClient("mongodb://localhost:27017/")

db= client["student_db"]
student_collection = db["Students"]

app = FastAPI() 
@app.get("/")

def home():
    return{
        "result" :"Welcome to imcc"
    }

@app.get ("/health")

def databse_check():
    try: 
        client.admin.command("ping")
        return {
            "message" : "Mongodb Connectiona Done Succefully"
             }
    except Exception as e:
        return {
            "message": "Mongodb conection is failed ",
            "Error ":  str(e)
    }
@app.post("/students", status_code=201)
def create_student(student: Student):
    # student_data = {
    #     "name": student.name,
    #     "email": student.email,
    #     "course": student.course,
    # }
    # student_data = student.model_dump()


    result = student_collection.insert_one(student.model_dump())
    return {
        "message": "Student created successfully",
        "student_id": str(result.inserted_id),
    }


def format_student(student):
    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "course": student["course"],
    }

@app.get("/students")
def get_students():

    students = student_collection.find()

    result = []

    for student in students:
        result.append(format_student(student))

    return result