from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.models import User
from app.repositories.user import UserRepository
from app.services.password import BcryptPasswordHasher
from app.services.token import JWTTokenService
from app.services.user import UserService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def get_user_service(session: AsyncSession = Depends(get_session)) -> UserService:
    hasher = BcryptPasswordHasher()
    repo = UserRepository(hasher, session)
    return UserService(repo)


async def get_current_user(
    token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_session)
) -> User:
    service = JWTTokenService()
    email = service.decode_token(token).get("sub")
    repo = UserRepository(session=session, hashed=None)
    user = await repo.get_by_email(email)

    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="User was not found")

    return user
