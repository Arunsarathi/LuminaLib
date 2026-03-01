import os
import shutil
from typing import BinaryIO
from app.domain.interfaces.storage import IStorageProvider
from app.core.config import settings

class LocalStorageProvider(IStorageProvider):
    def __init__(self):
        self.base_path = settings.LOCAL_STORAGE_PATH
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path, exist_ok=True)

    async def save_file(self, file_content: BinaryIO, filename: str) -> str:
        file_path = os.path.join(self.base_path, filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file_content, buffer)
        return file_path

    async def get_file(self, file_path: str) -> BinaryIO:
        return open(file_path, "rb")

    async def delete_file(self, file_path: str) -> None:
        if os.path.exists(file_path):
            os.remove(file_path)
