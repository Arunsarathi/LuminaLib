from sqlalchemy import String, Integer, DateTime, ForeignKey, UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from app.infrastructure.db.base import Base

class ReviewModel(Base):
    __tablename__ = "reviews"

    id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, init=False)
    user_id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), ForeignKey("users.id"))
    book_id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), ForeignKey("books.id"))
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, init=False)
