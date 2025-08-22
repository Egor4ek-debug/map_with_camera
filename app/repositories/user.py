from fastapi import Depends
from pydantic import EmailStr
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.interfaces.password_hasher import IPasswordHasher
from app.interfaces.user import IUserService
from app.models import User
from app.schemas.user import UserCreate


class UserRepository(IUserService):
    def __init__(
        self, hashed: IPasswordHasher, session: AsyncSession = Depends(get_session)
    ):
        super().__init__(session)
        self.hashed = hashed
        self.session = session

    async def get_by_email(self, email: EmailStr) -> User | None:
        query = await self.session.execute(select(User).filter_by(email=email))
        result = query.scalar_one_or_none()
        return result

    async def save(self, user: UserCreate) -> User:
        new_user = User(
            email=user.email,
            full_name=user.full_name,
            hashed_password=self.hashed.hash_password(user.password),
        )
        self.session.add(new_user)
        await self.session.commit()
        await self.session.refresh(new_user)
        return new_user
