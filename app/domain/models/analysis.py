from datetime import datetime
from uuid import UUID
from typing import Dict, Any
from pydantic import BaseModel, ConfigDict

class BookAnalysis(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    book_id: UUID
    summary: str
    sentiment_score: float = 0.0
    rolling_sentiment_summary: str = ""
    metadata: Dict[str, Any] = {}
    updated_at: datetime
