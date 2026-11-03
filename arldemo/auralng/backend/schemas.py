from pydantic import BaseModel
from typing import List, Dict

class ProviderConfig(BaseModel):
    api_key: str

class AIProvider(BaseModel):
    name: str
    config: ProviderConfig

class Transcription(BaseModel):
    text: str

class Question(BaseModel):
    text: str
    provider: str

class Conversation(BaseModel):
    question: str
    answer: str
    provider: str
