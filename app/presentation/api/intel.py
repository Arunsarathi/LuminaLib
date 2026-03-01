from fastapi import APIRouter, Depends, HTTPException
import uuid
from typing import List
from app.application.intelligence_service import IntelligenceService
from app.application.recommendation_service import RecommendationService
from app.domain.models.analysis import BookAnalysis
from app.domain.models.book import Book
from app.presentation.dependencies import get_intel_service, get_recommendation_service, get_current_user_id

router = APIRouter(tags=["intelligence"])

@router.get("/books/{book_id}/analysis", response_model=BookAnalysis)
async def get_book_analysis(
    book_id: uuid.UUID, 
    service: IntelligenceService = Depends(get_intel_service)
):
    analysis = await service.get_book_analysis(book_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found yet. It may still be processing.")
    return analysis

@router.get("/recommendations", response_model=List[Book])
async def get_recommendations(
    user_id: uuid.UUID = Depends(get_current_user_id),
    service: RecommendationService = Depends(get_recommendation_service)
):
    return await service.get_recommendations(user_id)
