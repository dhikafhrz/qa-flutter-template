import logging

def get_logger():
    logger = logging.getLogger("mobile_automation")
    logger.setLevel(logging.INFO)

    handler = logging.FileHandler("automation.log")
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger