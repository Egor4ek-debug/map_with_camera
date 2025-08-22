from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.di.hasher import get_hasher
from app.di.token import get_token_service
from app.interfaces.password_hasher import IPasswordHasher
from app.interfaces.token_service import ITokenService
from app.interfaces.user import IUserService
from app.models import User
from app.repositories.user import UserRepository
from app.services.token import JWTTokenService
from app.services.user import UserService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def get_user_repo(session: AsyncSession = Depends(get_session),
                  hasher: IPasswordHasher = Depends(get_hasher)) -> IUserService:
    return UserRepository(hasher, session)


def get_user_service(repo: IUserService = Depends(get_user_repo)) -> UserService:
    return UserService(repo)


async def get_current_user(
        token: str = Depends(oauth2_scheme), service: ITokenService = Depends(get_token_service),
        repo: IUserService = Depends(get_user_repo)
) -> User:
    email = service.decode_token(token).get("sub")
    user = await repo.get_by_email(email)

    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="User was not found")

    return user
