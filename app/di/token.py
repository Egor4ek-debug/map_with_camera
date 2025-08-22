from app.interfaces.token_service import ITokenService
from app.services.token import JWTTokenService


def get_token_service() -> ITokenService:
    return JWTTokenService()
