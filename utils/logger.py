
import logging
import os


def get_logger():

    # Create reports folder if it does not exist
    os.makedirs("reports", exist_ok=True)

    logger = logging.getLogger("SauceDemo")
    logger.setLevel(logging.INFO)

    # Avoid duplicate log handlers
    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        # Save logs into a file
        file_handler = logging.FileHandler(
            "reports/automation.log",
            encoding="utf-8"
        )

        file_handler.setFormatter(formatter)

        # Display logs in terminal
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
