import uuid
from typing import List
from app.domain.interfaces.recommendation import IRecommendationEngine
from app.domain.models.book import Book

class RecommendationService:
    def __init__(self, engine: IRecommendationEngine):
        self.engine = engine

    async def get_recommendations(self, user_id: uuid.UUID) -> List[Book]:
        return await self.engine.get_recommendations(user_id)
