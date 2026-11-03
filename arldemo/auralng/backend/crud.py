from typing import List, Dict
from . import schemas

# In-memory storage for simplicity
db: Dict[str, List] = {
    "providers": [],
    "conversations": [],
}

def create_provider(provider: schemas.AIProvider) -> schemas.AIProvider:
    db["providers"].append(provider)
    return provider

def get_providers() -> List[schemas.AIProvider]:
    return db["providers"]

def create_conversation(conversation: schemas.Conversation) -> schemas.Conversation:
    db["conversations"].append(conversation)
    return conversation

def get_conversations() -> List[schemas.Conversation]:
    return db["conversations"]
