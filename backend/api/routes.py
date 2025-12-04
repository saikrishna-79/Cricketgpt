# backend/api/routes.py
from fastapi import APIRouter
from pydantic import BaseModel
from backend.graph.graph import handle_query

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat(req: ChatRequest):
    response = handle_query(req.message)
    return {"output": response}
