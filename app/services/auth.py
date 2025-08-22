from asyncpg.pgproto.pgproto import timedelta
from fastapi import HTTPException, status

from app.interfaces.auth import IAuthRepository
from app.interfaces.password_hasher import IPasswordHasher
from app.interfaces.token_service import ITokenService
from app.interfaces.user import IUserService
from app.models import User
from app.schemas.auth import LoginRequest, TokenPair


class AuthService(IAuthRepository):
    def __init__(
        self,
        user_repo: IUserService,
        hasher: IPasswordHasher,
        token_service: ITokenService,
    ):
        self.user_repo = user_repo
        self.hasher = hasher
        self.token_service = token_service

    async def login(self, credentials: LoginRequest) -> TokenPair:
        user = await self.user_repo.get_by_email(credentials.email)
        if not user or not self.hasher.verify(
            credentials.password, user.hashed_password
        ):
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
            )

        return TokenPair(
            access_token=self.token_service.create_refresh_token(
                user.email, timedelta(minutes=30)
            ),
            refresh_token=self.token_service.create_refresh_token(
                user.email, timedelta(days=7)
            ),
        )

    async def get_current_user(self, token: str) -> User:
        email = self.token_service.decode_token(token).get("sub")
        user = await self.user_repo.get_by_email(email)
        if not user:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="User not found")
        return user
