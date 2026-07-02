import logging

logger = logging.getLogger(__name__)

def legacy_payment_service():
    """
    Processes payments.
    """
    try:
        logger.info("Processing legacy payment...")
    except Exception as e:
        logger.error(f"Error processing: {e}")
