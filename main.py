from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Fake database (dictionary)
users_db = {}

# Models
class Register(BaseModel):
    username: str
    password: str

class Login(BaseModel):
    username: str
    password: str

# Home route
@app.get("/")
def home():
    return {"message": "Welcome to Auth System 🚀"}

# Register API
@app.post("/register")
def register(user: Register):
    if user.username in users_db:
        return {"message": "User already exists ❌"}
    
    users_db[user.username] = user.password
    return {"message": "User registered successfully ✅"}

# Login API
@app.post("/login")
def login(user: Login):
    if user.username not in users_db:
        return {"message": "User not found ❌"}
    
    if users_db[user.username] != user.password:
        return {"message": "Wrong password ❌"}
    
    return {"message": "Login successful ✅"}