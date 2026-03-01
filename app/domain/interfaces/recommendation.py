

from abc import ABC, abstractmethod
from uuid import UUID
from typing import List
from app.domain.models.book import Book

class IRecommendationEngine(ABC):
    @abstractmethod
    async def get_recommendations(self, user_id: UUID, limit: int = 5) -> List[Book]:
        """Returns a list of recommended books for the user."""
        pass
