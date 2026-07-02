import logging
import os

logger = logging.getLogger(__name__)

def connect_to_database():
    """
    Connects to the database using credentials from environment variables.
    """
    try:
        password = os.getenv("DB_PASSWORD")
        logger.info("Connecting to DB...")
    except ConnectionError as e:
        logger.error(f"Connection failed: {e}")

def properly_named_function():
    """
    This function has a docstring and uses snake_case.
    """
    logger.info("Function executed.")
