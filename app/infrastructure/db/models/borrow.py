from sqlalchemy import DateTime, ForeignKey, UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from typing import Optional
from app.infrastructure.db.base import Base

class BorrowRecordModel(Base):
    __tablename__ = "borrow_records"

    id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, init=False)
    user_id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), ForeignKey("users.id"))
    book_id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), ForeignKey("books.id"))
    borrowed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, init=False)
    returned_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True, default=None, init=False)
