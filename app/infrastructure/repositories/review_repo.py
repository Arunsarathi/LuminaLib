from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.repositories.base_repo import BaseRepo
from app.infrastructure.db.models.review import ReviewModel

class ReviewRepo(BaseRepo[ReviewModel]):
    def __init__(self, session: AsyncSession):
        super().__init__(ReviewModel, session)
