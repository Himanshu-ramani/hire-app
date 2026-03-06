from sqlalchemy.orm import Session
from app.repositories import user_repository

def register_user(db: Session, user_data):
    existing_users = user_repository.get_users(db)

    for u in existing_users:
        if u.email == user_data.email:
            raise Exception("User already exists")

    return user_repository.create_user(
        db,
        user_data.name,
        user_data.email
    )


def get_all_users(db: Session):
    return user_repository.get_users(db)