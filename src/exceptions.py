"""Custom exceptions per l'applicazione."""


class UserAlreadyExistsError(Exception):
    """Lanciata quando username/email esiste già."""
    pass


class InvalidEmailError(Exception):
    """Lanciata quando email non è valida."""
    pass


class InvalidPasswordError(Exception):
    """Lanciata quando password non rispetta i criteri di sicurezza."""
    pass


class InvalidCredentialsError(Exception):
    """Lanciata quando credenziali (email/password) sono sbagliate."""
    pass


class UserNotFoundError(Exception):
    """Lanciata quando user_id non esiste."""
    pass