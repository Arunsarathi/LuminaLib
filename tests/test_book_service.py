import pytest
import io
import uuid
from app.domain.models.book import BookCreate
from app.infrastructure.db.models.book import BookModel
from app.core.exceptions import NotFoundError

@pytest.mark.asyncio
async def test_upload_book(book_service, mock_book_repo, mock_storage_provider):
    # Arrange
    book_in = BookCreate(title="Test Book", author="Test Author", tags=["test"])
    file_content = io.BytesIO(b"dummy content")
    filename = "test.txt"
    mock_storage_provider.save_file.return_value = "path/to/test.txt"
    
    # Mock the repo create to return a BookModel-like object
    mock_created_book = MagicMock()
    mock_created_book.id = uuid.uuid4()
    mock_created_book.title = book_in.title
    mock_created_book.author = book_in.author
    mock_created_book.tags = book_in.tags
    mock_created_book.file_path = "path/to/test.txt"
    mock_book_repo.create.return_value = mock_created_book

    # Act
    result = await book_service.upload_book(book_in, file_content, filename)

    # Assert
    assert result.title == book_in.title
    mock_storage_provider.save_file.assert_called_once_with(file_content, filename)
    mock_book_repo.create.assert_called_once()

@pytest.mark.asyncio
async def test_get_book_success(book_service, mock_book_repo, sample_book_id):
    # Arrange
    mock_book = MagicMock()
    mock_book.id = sample_book_id
    mock_book.title = "Existing Book"
    mock_book.author = "Author"
    mock_book.tags = []
    mock_book.file_path = "/path"
    mock_book_repo.get.return_value = mock_book

    # Act
    result = await book_service.get_book(sample_book_id)

    # Assert
    assert result.id == sample_book_id
    assert result.title == "Existing Book"
    mock_book_repo.get.assert_called_once_with(sample_book_id)

@pytest.mark.asyncio
async def test_get_book_not_found(book_service, mock_book_repo, sample_book_id):
    # Arrange
    mock_book_repo.get.return_value = None

    # Act & Assert
    with pytest.raises(NotFoundError):
        await book_service.get_book(sample_book_id)

@pytest.mark.asyncio
async def test_delete_book_success(book_service, mock_book_repo, mock_storage_provider, sample_book_id):
    # Arrange
    mock_book = MagicMock()
    mock_book.id = sample_book_id
    mock_book.file_path = "to/delete"
    mock_book_repo.get.return_value = mock_book
    mock_book_repo.delete.return_value = True

    # Act
    result = await book_service.delete_book(sample_book_id)

    # Assert
    assert result is True
    mock_storage_provider.delete_file.assert_called_once_with("to/delete")
    mock_book_repo.delete.assert_called_once_with(sample_book_id)

from unittest.mock import MagicMock
