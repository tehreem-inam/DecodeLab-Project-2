from sqlalchemy.orm import Session
from models import User


def create_user(db: Session, name: str, email: str):

    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:
        return None

    user = User(
        name=name,
        email=email
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_users(db: Session):
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    return (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )


def update_user(
    db: Session,
    user_id: int,
    name: str,
    email: str
):

    user = get_user(db, user_id)

    if not user:
        return None

    user.name = name
    user.email = email

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):

    user = get_user(db, user_id)

    if not user:
        return False

    db.delete(user)
    db.commit()

    return True