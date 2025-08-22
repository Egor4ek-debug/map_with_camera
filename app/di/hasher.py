from app.interfaces.password_hasher import IPasswordHasher
from app.services.password import BcryptPasswordHasher


def get_hasher() -> IPasswordHasher:
    return BcryptPasswordHasher()