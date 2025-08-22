from fastapi import HTTPException, status
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.interfaces.user import IUserService
from app.schemas.user import UserCreate, UserRead


class UserService:
    def __init__(
        self, user_repo: IUserService, session: AsyncSession = Depends(get_session)
    ):
        self.session = session
        self.user = user_repo

    async def create_user(self, data: UserCreate) -> UserRead:
        existing = await self.user.get_by_email(data.email)
        if existing:
            raise HTTPException(
                status.HTTP_409_CONFLICT, detail="The email is already exists"
            )
        user = await self.user.save(data)
        user_out = UserRead(id=user.id, email=user.email, full_name=user.full_name)
        return user_out
