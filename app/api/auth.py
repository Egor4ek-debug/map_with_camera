from fastapi import APIRouter
from fastapi.params import Depends

from app.di.auth import get_auth_services
from app.di.user import get_current_user, get_user_service
from app.schemas.auth import LoginRequest, TokenPair
from app.schemas.user import UserCreate, UserRead
from app.services.auth import AuthService
from app.services.user import UserService

router = APIRouter(tags=["Auth"])


@router.post("/register", response_model=UserRead)
async def register(
    user_data: UserCreate, services: UserService = Depends(get_user_service)
):
    return await services.create_user(user_data)


@router.post("/login", response_model=TokenPair)
async def login(
    credentials: LoginRequest, services: AuthService = Depends(get_auth_services)
):
    return await services.login(credentials)


@router.get("/me")
async def read_profile(user=Depends(get_current_user)):
    return {"email": user.email, "full_name": user.full_name}
