from abc import ABC, abstractmethod
from typing import BinaryIO

class IStorageProvider(ABC):
    @abstractmethod
    async def save_file(self, file_content: BinaryIO, filename: str) -> str:
        """Saves file and returns the path/identifier."""
        pass

    @abstractmethod
    async def get_file(self, file_path: str) -> BinaryIO:
        """Retrieves file content."""
        pass

    @abstractmethod
    async def delete_file(self, file_path: str) -> None:
        """Deletes file."""
        pass
