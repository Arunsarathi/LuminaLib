import uuid
from datetime import datetime
from typing import List, Optional, BinaryIO
from app.infrastructure.repositories.book_repo import BookRepo
from app.infrastructure.repositories.borrow_repo import BorrowRepo
from app.infrastructure.db.models.book import BookModel
from app.infrastructure.db.models.borrow import BorrowRecordModel
from app.domain.models.book import Book, BookCreate
from app.domain.models.borrow import BorrowRecord
from app.domain.interfaces.storage import IStorageProvider
from app.core.exceptions import NotFoundError, BusinessRuleViolationError

class BookService:
    def __init__(self, book_repo: BookRepo, borrow_repo: BorrowRepo, storage_provider: IStorageProvider):
        self.book_repo = book_repo
        self.borrow_repo = borrow_repo
        self.storage_provider = storage_provider

    async def upload_book(self, book_in: BookCreate, file: BinaryIO, filename: str) -> Book:
        file_path = await self.storage_provider.save_file(file, filename)
        
        db_book = BookModel(
            title=book_in.title,
            author=book_in.author,
            tags=book_in.tags,
            file_path=file_path
        )
        created = await self.book_repo.create(db_book)
        return Book.model_validate(created)

    async def list_books(self, skip: int = 0, limit: int = 10) -> List[Book]:
        books = await self.book_repo.list(skip, limit)
        return [Book.model_validate(b) for b in books]

    async def get_book(self, book_id: uuid.UUID) -> Book:
        book = await self.book_repo.get(book_id)
        if not book:
            raise NotFoundError("Book not found")
        return Book.model_validate(book)

    async def borrow_book(self, user_id: uuid.UUID, book_id: uuid.UUID) -> BorrowRecord:
        # Check if book exists
        book = await self.book_repo.get(book_id)
        if not book:
            raise NotFoundError("Book not found")

        # Check if already borrowed by this user
        existing = await self.borrow_repo.get_active_borrow(user_id, book_id)
        if existing:
            raise BusinessRuleViolationError("You have already borrowed this book")

        db_record = BorrowRecordModel(
            user_id=user_id,
            book_id=book_id
        )
        created = await self.borrow_repo.create(db_record)
        return BorrowRecord.model_validate(created)

    async def return_book(self, user_id: uuid.UUID, book_id: uuid.UUID) -> BorrowRecord:
        record = await self.borrow_repo.get_active_borrow(user_id, book_id)
        if not record:
            raise NotFoundError("No active borrow record found")

        updated = await self.borrow_repo.update(record.id, returned_at=datetime.utcnow())
        return BorrowRecord.model_validate(updated)

    async def update_book(self, book_id: uuid.UUID, **kwargs) -> Book:
        updated = await self.book_repo.update(book_id, **kwargs)
        if not updated:
            raise NotFoundError("Book not found")
        return Book.model_validate(updated)

    async def delete_book(self, book_id: uuid.UUID) -> bool:
        book = await self.book_repo.get(book_id)
        if not book:
            raise NotFoundError("Book not found")
        
        # Delete file from storage
        await self.storage_provider.delete_file(book.file_path)
        
        return await self.book_repo.delete(book_id)
