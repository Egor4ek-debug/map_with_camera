import os
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from jose import JWTError, jwt

from app.interfaces.token_service import ITokenService

SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = "HS256"


class JWTTokenService(ITokenService):
    def create_access_token(self, subject: str, expires_delta: timedelta) -> str:
        return self._create_token(subject, expires_delta)

    def create_refresh_token(self, subject: str, expire_delta: timedelta) -> str:
        return self._create_token(subject, expire_delta)

    @staticmethod
    def _create_token(subject: str, expires_delta: timedelta) -> str:
        to_encode = {"sub": subject, "exp": datetime.now(timezone.utc) + expires_delta}
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    def decode_token(self, token: str) -> dict:
        try:
            return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            )
