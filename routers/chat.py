from fastapi import APIRouter, HTTPException
from schemas import ChatRequest, ChatResponse
from llm import chat_with_deepseek, LLMError

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        reply = chat_with_deepseek(request.message)
        return {"reply": reply}
    except LLMError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="服务器内部错误")