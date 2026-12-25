
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


# Pydantic model
class User(BaseModel):
    id: int
    name: str
    email: str
    role: str


# Q4 - Retrieve all users
@app.get("/users", response_model=list[User])
def get_users():

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users
