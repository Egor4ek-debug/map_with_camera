from typing import Optional, Protocol

from pydantic import EmailStr

from app.models import User
from app.schemas.user import UserCreate


class IUserService(Protocol):

    async def get_by_email(self, email: EmailStr) -> Optional[User]: ...

    async def save(self, user: UserCreate) -> User: ...
