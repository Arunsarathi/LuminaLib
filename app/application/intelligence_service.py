import uuid
from app.infrastructure.repositories.analysis_repo import AnalysisRepo
from app.infrastructure.repositories.book_repo import BookRepo
from app.infrastructure.repositories.review_repo import ReviewRepo
from app.infrastructure.db.models.analysis import BookAnalysisModel
from app.domain.models.analysis import BookAnalysis
from app.domain.interfaces.llm import ILLMProvider
from app.infrastructure.llm.prompts import (
    SUMMARIZATION_SYSTEM_PROMPT, 
    SENTIMENT_ANALYSIS_SYSTEM_PROMPT,
    get_summarization_prompt,
    get_sentiment_prompt
)
from sqlalchemy import select

class IntelligenceService:
    def __init__(
        self, 
        analysis_repo: AnalysisRepo, 
        book_repo: BookRepo, 
        review_repo: ReviewRepo,
        llm_provider: ILLMProvider
    ):
        self.analysis_repo = analysis_repo
        self.book_repo = book_repo
        self.review_repo = review_repo
        self.llm_provider = llm_provider

    async def run_summarization(self, book_id: uuid.UUID):
        book = await self.book_repo.get(book_id)
        if not book:
            return

        # In a real app, we'd read the file content from storage
        # For simplicity in this demo, we'll use a placeholder content or just the title/author
        content = f"Title: {book.title}, Author: {book.author}. The content of the book is being analyzed."
        
        prompt = get_summarization_prompt(content)
        summary = await self.llm_provider.complete(prompt, system_prompt=SUMMARIZATION_SYSTEM_PROMPT)

        # Update book summary
        await self.book_repo.update(book_id, summary=summary)

        # Create/Update analysis record
        analysis = await self.analysis_repo.get_by_book_id(book_id)
        if analysis:
            await self.analysis_repo.update(analysis.id, summary=summary)
        else:
            db_analysis = BookAnalysisModel(
                book_id=book_id,
                summary=summary
            )
            await self.analysis_repo.create(db_analysis)

    async def update_sentiment_analysis(self, book_id: uuid.UUID):
        # Get all reviews for this book
        query = select(ReviewModel).where(ReviewModel.book_id == book_id)
        result = await self.review_repo.session.execute(query)
        reviews = result.scalars().all()
        
        if not reviews:
            return

        reviews_text = "\n".join([f"Rating: {r.rating}/5 - Comment: {r.comment}" for r in reviews])
        prompt = get_sentiment_prompt(reviews_text)
        sentiment_summary = await self.llm_provider.complete(prompt, system_prompt=SENTIMENT_ANALYSIS_SYSTEM_PROMPT)

        analysis = await self.analysis_repo.get_by_book_id(book_id)
        if analysis:
            await self.analysis_repo.update(analysis.id, rolling_sentiment_summary=sentiment_summary)
        # We don't create it here because summarization should have created it initially

    async def get_book_analysis(self, book_id: uuid.UUID) -> Optional[BookAnalysis]:
        analysis = await self.analysis_repo.get_by_book_id(book_id)
        if not analysis:
            return None
        return BookAnalysis.model_validate(analysis)
