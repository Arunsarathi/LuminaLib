from uuid import UUID
from typing import List, Set
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.recommendation import IRecommendationEngine
from app.domain.models.book import Book
from app.infrastructure.db.models.book import BookModel
from app.infrastructure.db.models.borrow import BorrowRecordModel

class ContentBasedRecommendationEngine(IRecommendationEngine):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_recommendations(self, user_id: UUID, limit: int = 5) -> List[Book]:
        # 1. Get user's borrow history
        borrow_query = select(BorrowRecordModel.book_id).where(BorrowRecordModel.user_id == user_id)
        borrow_result = await self.session.execute(borrow_query)
        borrowed_book_ids = set(borrow_result.scalars().all())

        if not borrowed_book_ids:
            # Fallback: return newest books if no history
            query = select(BookModel).order_by(BookModel.created_at.desc()).limit(limit)
            result = await self.session.execute(query)
            return [Book.model_validate(b) for b in result.scalars().all()]

        # 2. Extract tags from borrowed books
        tags_query = select(BookModel.tags).where(BookModel.id.in_(borrowed_book_ids))
        tags_result = await self.session.execute(tags_query)
        user_tags: Set[str] = set()
        for tags_list in tags_result.scalars().all():
            user_tags.update(tags_list)

        # 3. Find books with matching tags (excluding borrowed)
        all_books_query = select(BookModel).where(BookModel.id.notin_(borrowed_book_ids))
        all_books_result = await self.session.execute(all_books_query)
        all_books = all_books_result.scalars().all()

        # Simple score based on tag overlap
        scored_books = []
        for book in all_books:
            overlap = len(set(book.tags).intersection(user_tags))
            scored_books.append((overlap, book))

        scored_books.sort(key=lambda x: x[0], reverse=True)
        
        recommended = [Book.model_validate(b) for _, b in scored_books[:limit]]
        return recommended
        
