from . import schemas

async def get_ai_response(question: schemas.Question) -> str:
    # Placeholder for actual AI provider interaction
    return f"Response for '{question.text}' from {question.provider}"
