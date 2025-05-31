from fastapi import FastAPI  # <--- MAKE SURE THIS LINE IS PRESENT AND UNCOMMENTED
from dotenv import load_dotenv
from backend.chat_logic import chat_router  # Or backend.uvicorn_chat_logic_router, depending on your actual file name
import os

load_dotenv()

app = FastAPI()
app.include_router(chat_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
