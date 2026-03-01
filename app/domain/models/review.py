from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class ReviewBase(BaseModel):
    book_id: UUID
    rating: int = Field(ge=1, le=5)
    comment: str

class ReviewCreate(ReviewBase):
    pass

class Review(ReviewBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    user_id: UUID
    created_at: datetime
