import uuid
from app.infrastructure.repositories.review_repo import ReviewRepo
from app.infrastructure.repositories.borrow_repo import BorrowRepo
from app.infrastructure.db.models.review import ReviewModel
from app.domain.models.review import Review, ReviewCreate
from app.core.exceptions import BusinessRuleViolationError

class ReviewService:
    def __init__(self, review_repo: ReviewRepo, borrow_repo: BorrowRepo):
        self.review_repo = review_repo
        self.borrow_repo = borrow_repo

    async def submit_review(self, user_id: uuid.UUID, review_in: ReviewCreate) -> Review:
        # Business rule: Must have borrowed the book (ever) or currently have it?
        # The prompt says: "Prevent review if user hasn't borrowed book"
        # I'll check for any record (even if returned)
        from sqlalchemy import select, and_
        query = select(BorrowRecordModel).where(
            and_(
                BorrowRecordModel.user_id == user_id,
                BorrowRecordModel.book_id == review_in.book_id
            )
        )
        result = await self.borrow_repo.session.execute(query)
        record = result.scalar_one_or_none()
        
        if not record:
            raise BusinessRuleViolationError("You cannot review a book you haven't borrowed")

        db_review = ReviewModel(
            user_id=user_id,
            book_id=review_in.book_id,
            rating=review_in.rating,
            comment=review_in.comment
        )
        created = await self.review_repo.create(db_review)
        return Review.model_validate(created)
