from sqlalchemy.orm import Session
from app.repositories import user_repository
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.auth_schema import RegisterRequest
from app.core.logger import logger



def register_user(db: Session, user_data: RegisterRequest):

    existing = user_repository.get_user_by_email(db, user_data.email)
    logger.info(f"Register attempt for email={user_data.email}")


    if existing:
        raise Exception("Email already registered")
    logger.info(f"password {len(user_data.password)}")
    hashed_password = hash_password(user_data.password)

    return user_repository.create_user(
        db,
        user_data.name,
        user_data.email,
        hashed_password
    )


def login_user(db: Session, email: str, password: str):

    user = user_repository.get_user_by_email(db, email)

    if not user:
        raise Exception("User not found")

    if not verify_password(password, user.password):
        raise Exception("Invalid credentials")

    token = create_access_token({"sub": user.email})

    return {"access_token": token}