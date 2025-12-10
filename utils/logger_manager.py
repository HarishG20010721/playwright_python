import logging
import os
from datetime import datetime

# Global variable to hold the logger instance
LOGGER = None

def get_logger(log_file_name="test_log.log", log_dir="logs"):
    global LOGGER
    if LOGGER:
        return LOGGER  # return existing logger

    # Create logs directory if it doesn't exist
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    LOGGER = logging.getLogger("AutomationLogger")
    LOGGER.setLevel(logging.INFO)

    # Only add handlers once
    if not LOGGER.handlers:
        # File handler (all logs in single file)
        file_handler = logging.FileHandler(os.path.join(log_dir, log_file_name))
        file_handler.setLevel(logging.INFO)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # Add handlers
        LOGGER.addHandler(file_handler)
        LOGGER.addHandler(console_handler)

    return LOGGER
