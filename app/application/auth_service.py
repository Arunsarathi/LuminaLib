from app.infrastructure.repositories.user_repo import UserRepo
from app.infrastructure.db.models.user import UserModel
from app.domain.models.user import UserCreate, User
from app.core.security import get_password_hash, verify_password, create_access_token
from app.core.exceptions import AlreadyExistsError, UnauthorizedError

class AuthService:
    def __init__(self, user_repo: UserRepo):
        self.user_repo = user_repo

    async def signup(self, user_in: UserCreate) -> User:
        existing = await self.user_repo.get_by_email(user_in.email)
        if existing:
            raise AlreadyExistsError("Email already registered")
        
        hashed_password = get_password_hash(user_in.password)
        db_user = UserModel(
            email=user_in.email,
            hashed_password=hashed_password
        )
        created = await self.user_repo.create(db_user)
        return User.model_validate(created)

    async def login(self, email: str, password: str) -> str:
        user = await self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise UnauthorizedError("Invalid email or password")
        
        return create_access_token(data={"sub": str(user.id)})
