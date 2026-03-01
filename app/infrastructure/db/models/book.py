from sqlalchemy import String, DateTime, JSON, UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from typing import List
from app.infrastructure.db.base import Base

class BookModel(Base):
    __tablename__ = "books"

    id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, init=False)
    title: Mapped[str] = mapped_column(String(255), index=True)
    author: Mapped[str] = mapped_column(String(255), index=True)
    tags: Mapped[List[str]] = mapped_column(JSON, default=list)
    file_path: Mapped[str] = mapped_column(String(512))
    summary: Mapped[str] = mapped_column(String, nullable=True, default=None)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, init=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, init=False)
