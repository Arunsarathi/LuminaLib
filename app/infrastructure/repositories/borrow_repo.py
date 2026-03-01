from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import Optional
import uuid
from app.infrastructure.repositories.base_repo import BaseRepo
from app.infrastructure.db.models.borrow import BorrowRecordModel

class BorrowRepo(BaseRepo[BorrowRecordModel]):
    def __init__(self, session: AsyncSession):
        super().__init__(BorrowRecordModel, session)

    async def get_active_borrow(self, user_id: uuid.UUID, book_id: uuid.UUID) -> Optional[BorrowRecordModel]:
        query = select(self.model).where(
            and_(
                self.model.user_id == user_id,
                self.model.book_id == book_id,
                self.model.returned_at == None
            )
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
