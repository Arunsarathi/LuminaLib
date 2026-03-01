from sqlalchemy import String, Boolean, DateTime, UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from app.infrastructure.db.base import Base

class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, init=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, init=False)
