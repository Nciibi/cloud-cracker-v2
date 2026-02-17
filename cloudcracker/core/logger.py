import logging


class Logger:

    def __init__(self):

        self.logger = logging.getLogger("cloudcracker")

        handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s"
        )

        handler.setFormatter(formatter)

        self.logger.addHandler(handler)

        self.logger.setLevel(logging.INFO)

    def info(self, msg):

        self.logger.info(msg)

    def warning(self, msg):

        self.logger.warning(msg)

    def error(self, msg):

        self.logger.error(msg)
