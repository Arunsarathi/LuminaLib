import pytest
import uuid
from unittest.mock import AsyncMock, MagicMock
from app.application.book_service import BookService
from app.infrastructure.repositories.book_repo import BookRepo
from app.infrastructure.repositories.borrow_repo import BorrowRepo
from app.domain.interfaces.storage import IStorageProvider

@pytest.fixture
def mock_book_repo():
    repo = MagicMock(spec=BookRepo)
    repo.create = AsyncMock()
    repo.get = AsyncMock()
    repo.list = AsyncMock()
    repo.update = AsyncMock()
    repo.delete = AsyncMock()
    return repo

@pytest.fixture
def mock_borrow_repo():
    repo = MagicMock(spec=BorrowRepo)
    repo.get_active_borrow = AsyncMock()
    repo.create = AsyncMock()
    repo.update = AsyncMock()
    return repo

@pytest.fixture
def mock_storage_provider():
    provider = MagicMock(spec=IStorageProvider)
    provider.save_file = AsyncMock()
    provider.delete_file = AsyncMock()
    return provider

@pytest.fixture
def book_service(mock_book_repo, mock_borrow_repo, mock_storage_provider):
    return BookService(mock_book_repo, mock_borrow_repo, mock_storage_provider)

@pytest.fixture
def sample_book_id():
    return uuid.uuid4()

@pytest.fixture
def sample_user_id():
    return uuid.uuid4()
