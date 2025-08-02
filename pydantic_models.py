from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

# Defines the available free, open-source models we can use
class ModelName(str, Enum):
    LLAMA3 = "meta-llama/Llama-3-8b-chat-hf"
    MIXTRAL = "mistralai/Mixtral-8x7B-Instruct-v0.1"

# Pydantic model for the chat query input
class QueryInput(BaseModel):
    question: str
    session_id: str = Field(default=None)
    model: ModelName = Field(default=ModelName.LLAMA3)

# Pydantic model for the chat query response
class QueryResponse(BaseModel):
    answer: str
    session_id: str
    model: ModelName

# Pydantic model for listing document information
class DocumentInfo(BaseModel):
    id: int
    filename: str
    upload_timestamp: datetime

# Pydantic model for the document deletion request
class DeleteFileRequest(BaseModel):
    file_id: int