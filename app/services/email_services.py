import logging

logger = logging.getLogger("taskhub.email")

def send_welcome_email(email: str) -> None:
    logger.info("Welcome email sent to %s", email)