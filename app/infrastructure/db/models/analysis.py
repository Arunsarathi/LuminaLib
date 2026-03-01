from sqlalchemy import String, Float, DateTime, ForeignKey, JSON, UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from typing import Dict, Any
from app.infrastructure.db.base import Base

class BookAnalysisModel(Base):
    __tablename__ = "book_analysis"

    id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, init=False)
    book_id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), ForeignKey("books.id"), unique=True)
    summary: Mapped[str] = mapped_column(String)
    sentiment_score: Mapped[float] = mapped_column(Float, default=0.0)
    rolling_sentiment_summary: Mapped[str] = mapped_column(String, default="")
    metadata_json: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, init=False)
