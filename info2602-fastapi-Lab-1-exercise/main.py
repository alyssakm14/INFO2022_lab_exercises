from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
async def hello_world():
    return 'Hello, World!'


### New Function
@app.get('/students')
async def get_students():
    return data


### End of new function

@app.get('/students/{id}')
async def get_student(id):
    for student in data:
        if student['id'] == id:  # Only return the student if the ID matches
            return student


@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref:  # select only the students with a given meal preference
                filtered_students.append(student)  # add match student to the result
        return filtered_students
    return data


@app.get("/stats")
def get_stats():
    stats = {}
    for entry in data:
        # Count Meal Preferences
        meal = entry.get("choice")
        stats[meal] = stats.get(meal, 0) + 1

        # Count Programmes
        prog = entry.get("programme")
        stats[prog] = stats.get(prog, 0) + 1

    return stats


@app.get("/add/{a}/{b}")
def add(a: float, b: float):
    return {"result": a + b}


@app.get("/subtract/{a}/{b}")
def subtract(a: float, b: float):
    return {"result": a - b}


@app.get("/multiply/{a}/{b}")
def multiply(a: float, b: float):
    return {"result": a * b}


@app.get("/divide/{a}/{b}")
def divide(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}