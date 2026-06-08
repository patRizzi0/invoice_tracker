"""Service layer per autenticazione e gestione utenti."""

import re
from werkzeug.security import check_password_hash, generate_password_hash

from src.database import session_local
from src.exceptions import (
    InvalidCredentialsError,
    InvalidEmailError,
    InvalidPasswordError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from src.models import User


def validate_email(email: str) -> None:
    """
    Valida il formato dell'email.

    Args:
        email: L'email da validare.

    Raises:
        InvalidEmailError: Se il formato dell'email non e valido.
    """
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        raise InvalidEmailError("Email non valida")


def validate_password(password: str) -> None:
    """
    Valida la password secondo i criteri di sicurezza.

    Criteri:
        - Minimo 8 caratteri
        - Almeno 1 lettera maiuscola
        - Almeno 1 numero

    Args:
        password: La password da validare.

    Raises:
        InvalidPasswordError: Se la password non rispetta i criteri.
    """
    if len(password) < 8:
        raise InvalidPasswordError("Password deve essere almeno 8 caratteri")

    if not any(c.isupper() for c in password):
        raise InvalidPasswordError("Password deve contenere almeno 1 maiuscola")

    if not any(c.isdigit() for c in password):
        raise InvalidPasswordError("Password deve contenere almeno 1 numero")


class UserService:
    """Service layer per operazioni su utenti."""

    @staticmethod
    def register(username: str, email: str, password: str) -> User:
        """
        Registra un nuovo utente.

        Valida email, password, e controlla che username/email non siano gia registrati.

        Args:
            username: Username univoco per il nuovo utente.
            email: Email univoca per il nuovo utente.
            password: Password in plaintext (verra hashata).

        Returns:
            User: L'utente appena creato.

        Raises:
            InvalidEmailError: Se l'email non e valida.
            InvalidPasswordError: Se la password non rispetta i criteri.
            UserAlreadyExistsError: Se username o email sono gia registrati.
        """
        # Validazioni
        validate_email(email)
        validate_password(password)

        db = session_local()
        try:
            # Controlla username
            existing_username = db.query(User).filter(User.username == username).first()
            if existing_username:
                raise UserAlreadyExistsError(f"Username '{username}' e gia registrato")

            # Controlla email
            existing_email = db.query(User).filter(User.email == email).first()
            if existing_email:
                raise UserAlreadyExistsError(f"Email '{email}' e gia registrata")

            # Crea e salva l'utente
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
        """
        Autentica un utente tramite email e password.

        Args:
            email: Email dell'utente.
            password: Password in plaintext.

        Returns:
            User: L'utente autenticato.

        Raises:
            InvalidCredentialsError: Se email non esiste o password e sbagliata.
        """
        db = session_local()
        try:
            user = db.query(User).filter(User.email == email).first()

            if not user:
                raise InvalidCredentialsError("Email o password sbagliata")

            if not check_password_hash(user.password_hash, password):
                raise InvalidCredentialsError("Email o password sbagliata")

            return user
        finally:
            db.close()

    @staticmethod
    def get_user(user_id: int) -> User:
        """
        Recupera un utente per ID.

        Args:
            user_id: ID dell'utente.

        Returns:
            User: L'utente trovato.

        Raises:
            UserNotFoundError: Se l'utente non esiste.
        """
        db = session_local()
        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                raise UserNotFoundError(f"Utente con ID {user_id} non trovato")

            return user
        finally:
            db.close()
