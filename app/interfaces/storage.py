from typing import Protocol

from fastapi import UploadFile


class IStorage(Protocol):
    async def save_file(self, file: UploadFile, object_name: str) -> str: ...
