from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.repositories.user import UserRepository
from app.services.auth import AuthService
from app.services.password import BcryptPasswordHasher
from app.services.token import JWTTokenService


def get_auth_services(session: AsyncSession = Depends(get_session)) -> AuthService:
    hasher = BcryptPasswordHasher()
    repo = UserRepository(hasher, session)
    token_service = JWTTokenService()
    return AuthService(repo, hasher, token_service)
