from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
import uuid
from app.application.review_service import ReviewService
from app.application.intelligence_service import IntelligenceService
from app.domain.models.review import Review, ReviewCreate
from app.presentation.dependencies import get_review_service, get_current_user_id, get_intel_service
from app.core.exceptions import BusinessRuleViolationError

router = APIRouter(prefix="/books", tags=["reviews"])

@router.post("/{book_id}/reviews", response_model=Review, status_code=status.HTTP_201_CREATED)
async def submit_review(
    book_id: uuid.UUID,
    review_in: ReviewCreate,
    background_tasks: BackgroundTasks,
    service: ReviewService = Depends(get_review_service),
    intel_service: IntelligenceService = Depends(get_intel_service),
    user_id: uuid.UUID = Depends(get_current_user_id)
):
    if book_id != review_in.book_id:
        raise HTTPException(status_code=400, detail="Book ID mismatch")
        
    try:
        review = await service.submit_review(user_id, review_in)
        
        # Trigger async sentiment analysis update
        background_tasks.add_task(intel_service.update_sentiment_analysis, book_id)
        
        return review
    except BusinessRuleViolationError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)
