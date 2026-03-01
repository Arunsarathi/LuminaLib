from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
import uuid
from app.infrastructure.repositories.base_repo import BaseRepo
from app.infrastructure.db.models.analysis import BookAnalysisModel

class AnalysisRepo(BaseRepo[BookAnalysisModel]):
    def __init__(self, session: AsyncSession):
        super().__init__(BookAnalysisModel, session)

    async def get_by_book_id(self, book_id: uuid.UUID) -> Optional[BookAnalysisModel]:
        query = select(self.model).where(self.model.book_id == book_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
