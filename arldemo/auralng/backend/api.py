from fastapi import APIRouter, WebSocket
from . import crud, schemas, services

router = APIRouter()

@router.post("/providers/", response_model=schemas.AIProvider)
def create_provider(provider: schemas.AIProvider):
    return crud.create_provider(provider)

@router.get("/providers/", response_model=list[schemas.AIProvider])
def get_providers():
    return crud.get_providers()

@router.websocket("/ws/transcribe/")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        # For now, just echo back the data
        await websocket.send_text(f"Transcription: {data}")

@router.post("/ask/", response_model=schemas.Conversation)
async def ask_question(question: schemas.Question):
    answer = await services.get_ai_response(question)
    conversation = schemas.Conversation(
        question=question.text,
        answer=answer,
        provider=question.provider
    )
    return crud.create_conversation(conversation)

@router.get("/history/", response_model=list[schemas.Conversation])
def get_history():
    return crud.get_conversations()
