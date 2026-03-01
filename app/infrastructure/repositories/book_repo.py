from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.repositories.base_repo import BaseRepo
from app.infrastructure.db.models.book import BookModel

class BookRepo(BaseRepo[BookModel]):
    def __init__(self, session: AsyncSession):
        super().__init__(BookModel, session)
