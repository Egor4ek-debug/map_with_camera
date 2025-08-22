from fastapi import Depends

from app.di.hasher import get_hasher
from app.di.token import get_token_service
from app.di.user import get_user_repo
from app.interfaces.password_hasher import IPasswordHasher
from app.interfaces.token_service import ITokenService
from app.interfaces.user import IUserService
from app.services.auth import AuthService


def get_auth_services(repo: IUserService = Depends(get_user_repo),
                      token_service: ITokenService = Depends(get_token_service),
                      hasher: IPasswordHasher = Depends(get_hasher)) -> AuthService:
    return AuthService(repo, hasher, token_service)
