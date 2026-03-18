import bcrypt
from datetime import datetime, timedelta, timezone
from jose import jwt
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.user import User


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )


def get_password_hash(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = db.query(User).filter(User.email == email).first()
    if user is None or not verify_password(password, user.hashed_password):
        return None
    return user


def create_access_token(subject: str, expires_delta: timedelta) -> str:
    expire = datetime.now(timezone.utc) + expires_delta
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def ensure_seed_user(db: Session) -> None:
    existing = db.query(User).filter(User.email == settings.seed_admin_email).first()
    if existing:
        return
    db.add(
        User(
            email=settings.seed_admin_email,
            full_name="Meridian Admin",
            hashed_password=get_password_hash(settings.seed_admin_password),
            is_active=True,
        )
    )
    db.commit()
