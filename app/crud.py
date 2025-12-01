from sqlalchemy.orm import Session
from . import models, auth


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def create_user(db: Session, email: str, password: str, name: str | None = None):
    hashed_password = auth.get_password_hash(password)
    user = models.User(
        email=email,
        password_hash=hashed_password,
        name=name
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user_profile(db: Session, user: models.User, name: str | None, bio: str | None):
    if name is not None:
        user.name = name
    if bio is not None:
        user.bio = bio

    db.add(user)
    db.commit()
    db.refresh(user)
    return user
