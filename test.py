from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Example: add two numbers with query parameters
@app.get("/sushma/babu")
def add(a: int, b: int):
    return {"result": a + b}

class SubtractModel(BaseModel):
    a: int
    b: int

@app.post("/sushma/sub")
def subtract(a: int, b: int):
    return {"result": a - b}

@app.post("/subract")
def subtract_number(model: SubtractModel):
    return {"result": model.a - model.b}

user_db = {
     1: {"name": "sushma", "age": 20}, 
     2: {"name": "Mukesh", "age": 30},
     3: {"name": "babu", "age": 29}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/toupdate/{user_id}")
def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}


@app.delete("/user/delelte/{user_id}")
def delete(user_id: int, user: User):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}
    
  