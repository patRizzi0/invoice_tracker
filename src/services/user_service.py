from werkzeug.security import check_password_hash, generate_password_hash

from src.database import session_local
from src.models import User


class UserService:
    @staticmethod
    def register(username: str, email: str, password: str) -> User:
        db = session_local()
        try:
            if "@" not in email:
                raise ValueError("Email non valida")

            existing_user = db.query(User).filter(User.username == username).first()
            if existing_user:
                raise ValueError("Username gia registrato")

            existing_email = db.query(User).filter(User.email == email).first()
            if existing_email:
                raise ValueError("Email gia registrata")

            password_hash = generate_password_hash(password)
            user = User(username=username, email=email, password_hash=password_hash)
            db.add(user)
            db.commit()
            db.refresh(user)

            return user
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    @staticmethod
    def login(email: str, password: str) -> User:
        db = session_local()
        try:
            user = db.query(User).filter(User.email == email).first()

            if not user:
                raise ValueError("Email non trovata")

            if not check_password_hash(user.password_hash, password):
                raise ValueError("Password sbagliata")

            return user
        finally:
            db.close()

    @staticmethod
    def get_user(user_id: int) -> User:
        db = session_local()
        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                raise ValueError("User non trovato")

            return user
        finally:
            db.close()
