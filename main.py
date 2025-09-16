# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Any
from agent_module import run_agent

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    chat_history: List[Any] = []  # thêm field chat_history

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    reply = run_agent({
        "input": req.message,
        "chat_history": req.chat_history
    })
    return {"reply": reply}
