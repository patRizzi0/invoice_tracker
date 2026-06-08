"""Controller per autenticazione e gestione utenti."""

from flask import Blueprint, request, jsonify
from flask.views import MethodView
from loguru import logger

from src.exceptions import (
    InvalidCredentialsError,
    InvalidEmailError,
    InvalidPasswordError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from src.services.user_service import UserService
from src.models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def serialize_user(user: User) -> dict:
    """Converte un oggetto User in dict per la risposta JSON."""
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at.isoformat() if user.created_at else None,
        "updated_at": user.updated_at.isoformat() if user.updated_at else None,
    }


class RegisterView(MethodView):
    """Endpoint per la registrazione di nuovi utenti."""

    def post(self):
        """Registra un nuovo utente.

        Body JSON:
            - username (str): Username univoco
            - email (str): Email valida
            - password (str): Password che rispetta i criteri di sicurezza
        """
        try:
            data = request.get_json()

            if not data:
                logger.warning("Registrazione: body JSON vuoto")
                return (
                    jsonify({"error": "Body JSON richiesto"}),
                    400,
                )

            username = data.get("username", "").strip()
            email = data.get("email", "").strip()
            password = data.get("password", "").strip()

            if not all([username, email, password]):
                logger.warning(
                    "Registrazione: campi mancanti",
                    fields={"username": bool(username), "email": bool(email), "password": bool(password)}
                )
                return (
                    jsonify({"error": "Username, email e password sono obbligatori"}),
                    400,
                )

            user = UserService.register(username, email, password)
            logger.info("Utente registrato", user_id=user.id, username=username)
            return (
                jsonify({
                    "message": "Registrazione completata con successo",
                    "user": serialize_user(user),
                }),
                201,
            )

        except InvalidEmailError as e:
            logger.warning("Registrazione fallita: email non valida", error=str(e))
            return jsonify({"error": str(e)}), 400

        except InvalidPasswordError as e:
            logger.warning("Registrazione fallita: password non valida", error=str(e))
            return jsonify({"error": str(e)}), 400

        except UserAlreadyExistsError as e:
            logger.warning("Registrazione fallita: utente già esiste", error=str(e))
            return jsonify({"error": str(e)}), 409

        except ValueError as e:
            logger.error("Registrazione fallita: errore di validazione", error=str(e))
            return jsonify({"error": "Errore di validazione"}), 400

        except Exception as e:
            logger.error("Errore inaspettato durante registrazione", error=str(e), exc_info=True)
            return jsonify({"error": "Errore interno del server"}), 500


class LoginView(MethodView):
    """Endpoint per l'autenticazione degli utenti."""

    def post(self):
        """Autentica un utente.

        Body JSON:
            - email (str): Email dell'utente
            - password (str): Password in plaintext
        """
        try:
            data = request.get_json()

            if not data:
                logger.warning("Login: body JSON vuoto")
                return jsonify({"error": "Body JSON richiesto"}), 400

            email = data.get("email", "").strip()
            password = data.get("password", "").strip()

            if not email or not password:
                logger.warning("Login: campi mancanti", fields={"email": bool(email), "password": bool(password)})
                return jsonify({"error": "Email e password sono obbligatorie"}), 400

            user = UserService.login(email, password)
            logger.info("Utente autenticato", user_id=user.id, email=email)
            return (
                jsonify({
                    "message": "Autenticazione completata con successo",
                    "user": serialize_user(user),
                }),
                200,
            )

        except InvalidCredentialsError as e:
            logger.warning("Login fallito: credenziali non valide", email=data.get("email") if data else None)
            return jsonify({"error": str(e)}), 401

        except Exception as e:
            logger.error("Errore inaspettato durante login", error=str(e), exc_info=True)
            return jsonify({"error": "Errore interno del server"}), 500


class UserView(MethodView):
    """Endpoint per recuperare informazioni utente."""

    def get(self, user_id: int):
        """Recupera i dettagli di un utente per ID.

        Args:
            user_id: ID dell'utente
        """
        try:
            if not isinstance(user_id, int) or user_id <= 0:
                logger.warning("Get user: ID non valido", user_id=user_id)
                return jsonify({"error": "ID utente non valido"}), 400

            user = UserService.get_user(user_id)
            logger.info("Utente recuperato", user_id=user_id)
            return (
                jsonify({
                    "message": "Utente trovato",
                    "user": serialize_user(user),
                }),
                200,
            )

        except UserNotFoundError as e:
            logger.warning("Get user: utente non trovato", user_id=user_id)
            return jsonify({"error": str(e)}), 404

        except ValueError as e:
            logger.error("Get user: errore di validazione", user_id=user_id, error=str(e))
            return jsonify({"error": "Errore di validazione"}), 400

        except Exception as e:
            logger.error("Errore inaspettato durante recupero utente", user_id=user_id, error=str(e), exc_info=True)
            return jsonify({"error": "Errore interno del server"}), 500


auth_bp.add_url_rule("/register", view_func=RegisterView.as_view("register"))
auth_bp.add_url_rule("/login", view_func=LoginView.as_view("login"))
auth_bp.add_url_rule("/users/<int:user_id>", view_func=UserView.as_view("get_user"))


@auth_bp.errorhandler(400)
def bad_request(error):
    """Handler per errori 400."""
    logger.warning("Bad request", error=str(error))
    return jsonify({"error": "Richiesta non valida"}), 400


@auth_bp.errorhandler(404)
def not_found(error):
    """Handler per errori 404."""
    logger.warning("Not found", error=str(error))
    return jsonify({"error": "Risorsa non trovata"}), 404


@auth_bp.errorhandler(500)
def internal_error(error):
    """Handler per errori 500."""
    logger.error("Internal server error", error=str(error), exc_info=True)
    return jsonify({"error": "Errore interno del server"}), 500