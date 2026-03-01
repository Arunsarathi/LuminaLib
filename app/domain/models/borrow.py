from datetime import datetime
from uuid import UUID
from typing import Optional
from pydantic import BaseModel, ConfigDict

class BorrowRecordBase(BaseModel):
    book_id: UUID

class BorrowRecord(BorrowRecordBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    user_id: UUID
    borrowed_at: datetime
    returned_at: Optional[datetime] = None
