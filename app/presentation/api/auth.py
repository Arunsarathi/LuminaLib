from fastapi import APIRouter, Depends, HTTPException, status
from app.application.auth_service import AuthService
from app.domain.models.user import UserCreate, User
from app.presentation.dependencies import get_auth_service
from app.core.exceptions import AlreadyExistsError, UnauthorizedError

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", response_model=User, status_code=status.HTTP_201_CREATED)
async def signup(user_in: UserCreate, service: AuthService = Depends(get_auth_service)):
    try:
        return await service.signup(user_in)
    except AlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)

@router.post("/login")
async def login(user_in: UserCreate, service: AuthService = Depends(get_auth_service)):
    try:
        token = await service.login(user_in.email, user_in.password)
        return {"access_token": token, "token_type": "bearer"}
    except UnauthorizedError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=e.message)
