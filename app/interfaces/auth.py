from typing import Protocol

from app.models import User
from app.schemas.auth import LoginRequest, TokenPair


class IAuthRepository(Protocol):
    async def get_current_user(self, token: str) -> User: ...

    async def login(self, credentials: LoginRequest) -> TokenPair: ...
