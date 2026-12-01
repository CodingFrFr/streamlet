from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, status
from userdb import add_user, get_user
from pydantic import BaseModel, Field
from pyngrok import ngrok
from typing import List
import uvicorn

app = FastAPI(title="Streamlet API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Existing Pydantic Schemas ---
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    display_name: str = Field(..., min_length=1)
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    user_id: int
    username: str
    display_name: str
    
class echo():
    info: str

# --- HTTP Routes ---
@app.post("/api/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate):
    success = add_user(user.username, user.display_name, user.password)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Username '{user.username}' already exists."
        )
    return {"message": "User registered successfully"}

@app.post("/api/login", response_model=UserResponse)
def login_user(credentials: UserLogin):
    user_data = get_user(credentials.username, credentials.password)
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    
    user_id, username, display_name = user_data
    return {
        "user_id": user_id,
        "username": username,
        "display_name": display_name
    }

@app.get("/api")
def open_api():
    return {"register" : "api/register","login" : "api/login"}
    
@app.get("/ping")
def pong():
    return "pong"

@app.get("/")
def open_api():
    return "nuh uh."


if __name__ == "__main__":
    input("Confirm ngrok/uvicord API endpoint?\n")
    ngrok.set_auth_token("3K1UrkTasiLWOoqGxImWXtohCRt_7rZGzei6nvS97sDL9FpU8")
    tunnel = ngrok.connect(8080)
    
    print(tunnel.public_url)
    uvicorn.run("API:app", host="0.0.0.0", port=8080, reload=True)
