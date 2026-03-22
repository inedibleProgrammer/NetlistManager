import logging
import sys
import os
from datetime import datetime

# This represents the actual SPICE netlist text
VOLTAGE_DIVIDER_NET = """
* Simple Voltage Divider
V0 gnd n1 10
R1 n1 n2 1000
R2 n2 gnd 2000
"""


def setup_logger():
    """
    Configures the logger with both Console and Timestamped File handlers.
    """
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filepath = os.path.join(log_dir, f"{timestamp}.log")

    logger = logging.getLogger("voltage_divider")
    logger.setLevel(logging.DEBUG)

    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)
    console_handler.setLevel(logging.INFO)
    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(log_filepath)
    file_handler.setFormatter(log_format)
    file_handler.setLevel(logging.DEBUG)
    logger.addHandler(file_handler)

    logger.info(f"Log file created at: {log_filepath}")
    return logger


if __name__ == "__main__":
    logger = None

    try:
        logger = setup_logger()
        logger.info("Program Start")

    except Exception as e:
        if logger:
            logger.error(f"An unexpected error occurred: {e}", exc_info=True)
        else:
            print(f"Critical Failure before logger init: {e}")
        sys.exit(1)

    logger.info("Program End")
