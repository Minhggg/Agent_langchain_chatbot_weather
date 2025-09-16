# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Any
from agent_module import run_agent

app = FastAPI()

# Bật CORS để frontend (ví dụ deploy ở Vercel) gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Có thể thay "*" bằng domain frontend để bảo mật hơn
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model request body
class ChatRequest(BaseModel):
    message: str
    chat_history: List[Any] = []  # lưu lịch sử chat

# Root endpoint cho dễ test
@app.get("/")
def root():
    return {"message": "Backend is running!"}

# API chính để chat
@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    # Nếu run_agent là async thì thay thành "await run_agent(...)"
    reply = run_agent({
        "input": req.message,
        "chat_history": req.chat_history
    })
    return {"reply": reply}
