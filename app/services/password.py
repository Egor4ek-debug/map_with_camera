from passlib.context import CryptContext

from app.interfaces.password_hasher import IPasswordHasher


class BcryptPasswordHasher(IPasswordHasher):
    def __init__(self):
        self._ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def hash_password(self, raw_password: str) -> str:
        return self._ctx.hash(raw_password)

    def verify(self, raw_password: str, hashed: str) -> bool:
        return self._ctx.verify(raw_password, hashed)
