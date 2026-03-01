from datetime import datetime
from uuid import UUID
from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class BookBase(BaseModel):
    title: str
    author: str
    tags: List[str] = []

class BookCreate(BookBase):
    pass

class Book(BookBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    file_path: str
    summary: Optional[str] = None
    created_at: datetime
    updated_at: datetime
