from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form, BackgroundTasks
from typing import List, Optional
import uuid
import json
from app.application.book_service import BookService
from app.application.intelligence_service import IntelligenceService
from app.domain.models.book import Book, BookCreate
from app.domain.models.borrow import BorrowRecord
from app.presentation.dependencies import get_book_service, get_current_user_id, get_intel_service
from app.core.exceptions import NotFoundError, BusinessRuleViolationError

router = APIRouter(prefix="/books", tags=["books"])

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def upload_book(
    background_tasks: BackgroundTasks,
    title: str = Form(...),
    author: str = Form(...),
    tags: str = Form(...), # JSON string
    file: UploadFile = File(...),
    service: BookService = Depends(get_book_service),
    intel_service: IntelligenceService = Depends(get_intel_service),
    user_id: uuid.UUID = Depends(get_current_user_id)
):
    try:
        tags_list = json.loads(tags)
        book_in = BookCreate(title=title, author=author, tags=tags_list)
        book = await service.upload_book(book_in, file.file, file.filename)
        
        # Trigger async summarization
        background_tasks.add_task(intel_service.run_summarization, book.id)
        
        return book
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[Book])
async def list_books(
    skip: int = 0, 
    limit: int = 10, 
    service: BookService = Depends(get_book_service)
):
    return await service.list_books(skip, limit)

@router.post("/{book_id}/borrow", response_model=BorrowRecord)
async def borrow_book(
    book_id: uuid.UUID, 
    user_id: uuid.UUID = Depends(get_current_user_id),
    service: BookService = Depends(get_book_service)
):
    try:
        return await service.borrow_book(user_id, book_id)
    except (NotFoundError, BusinessRuleViolationError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)

@router.post("/{book_id}/return", response_model=BorrowRecord)
async def return_book(
    book_id: uuid.UUID, 
    user_id: uuid.UUID = Depends(get_current_user_id),
    service: BookService = Depends(get_book_service)
):
    try:
        return await service.return_book(user_id, book_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)

@router.put("/{book_id}", response_model=Book)
async def update_book(
    book_id: uuid.UUID,
    title: Optional[str] = Form(None),
    author: Optional[str] = Form(None),
    service: BookService = Depends(get_book_service),
    user_id: uuid.UUID = Depends(get_current_user_id)
):
    update_data = {}
    if title: update_data["title"] = title
    if author: update_data["author"] = author
    
    try:
        return await service.update_book(book_id, **update_data)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: uuid.UUID,
    service: BookService = Depends(get_book_service),
    user_id: uuid.UUID = Depends(get_current_user_id)
):
    try:
        await service.delete_book(book_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
