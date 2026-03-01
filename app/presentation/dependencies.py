import uuid
from typing import AsyncGenerator, Annotated
from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db.session import get_db
from app.core.config import settings
from app.core.security import decode_access_token
from app.core.exceptions import UnauthorizedError

# Repositories
from app.infrastructure.repositories.user_repo import UserRepo
from app.infrastructure.repositories.book_repo import BookRepo
from app.infrastructure.repositories.borrow_repo import BorrowRepo
from app.infrastructure.repositories.review_repo import ReviewRepo
from app.infrastructure.repositories.analysis_repo import AnalysisRepo

# Services
from app.application.auth_service import AuthService
from app.application.book_service import BookService
from app.application.review_service import ReviewService
from app.application.intelligence_service import IntelligenceService
from app.application.recommendation_service import RecommendationService

# Providers
from app.infrastructure.storage.local_storage import LocalStorageProvider
from app.infrastructure.llm.ollama_provider import OllamaLLMProvider
from app.infrastructure.llm.groq_provider import GroqLLMProvider
from app.infrastructure.llm.mock_provider import MockLLMProvider
from app.infrastructure.recommendation.content_based import ContentBasedRecommendationEngine

# --- Providers ---

def get_storage_provider():
    if settings.STORAGE_PROVIDER == "local":
        return LocalStorageProvider()
    # S3 would go here
    return LocalStorageProvider()

def get_llm_provider():
    if settings.LLM_PROVIDER == "ollama":
        return OllamaLLMProvider()
    if settings.LLM_PROVIDER == "groq":
        return GroqLLMProvider()
    return MockLLMProvider()

# --- Repositories ---

def get_user_repo(db: AsyncSession = Depends(get_db)):
    return UserRepo(db)

def get_book_repo(db: AsyncSession = Depends(get_db)):
    return BookRepo(db)

def get_borrow_repo(db: AsyncSession = Depends(get_db)):
    return BorrowRepo(db)

def get_review_repo(db: AsyncSession = Depends(get_db)):
    return ReviewRepo(db)

def get_analysis_repo(db: AsyncSession = Depends(get_db)):
    return AnalysisRepo(db)

# --- Services ---

def get_auth_service(user_repo: UserRepo = Depends(get_user_repo)):
    return AuthService(user_repo)

def get_book_service(
    book_repo: BookRepo = Depends(get_book_repo),
    borrow_repo: BorrowRepo = Depends(get_borrow_repo),
    storage: LocalStorageProvider = Depends(get_storage_provider)
):
    return BookService(book_repo, borrow_repo, storage)

def get_review_service(
    review_repo: ReviewRepo = Depends(get_review_repo),
    borrow_repo: BorrowRepo = Depends(get_borrow_repo)
):
    return ReviewService(review_repo, borrow_repo)

def get_intel_service(
    analysis_repo: AnalysisRepo = Depends(get_analysis_repo),
    book_repo: BookRepo = Depends(get_book_repo),
    review_repo: ReviewRepo = Depends(get_review_repo),
    llm: OllamaLLMProvider = Depends(get_llm_provider)
):
    return IntelligenceService(analysis_repo, book_repo, review_repo, llm)

def get_recommendation_service(db: AsyncSession = Depends(get_db)):
    engine = ContentBasedRecommendationEngine(db)
    return RecommendationService(engine)

# --- Auth Dependency ---

async def get_current_user_id(authorization: Annotated[str, Header()] = None) -> uuid.UUID:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid token",
        )
    
    token = authorization.split(" ")[1]
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise UnauthorizedError("Invalid token payload")
        return uuid.UUID(user_id)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
