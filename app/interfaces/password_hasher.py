from typing import Protocol


class IPasswordHasher(Protocol):
    def hash_password(self, raw_password: str) -> str: ...

    def verify(self, raw_password: str, hashed: str) -> bool: ...
