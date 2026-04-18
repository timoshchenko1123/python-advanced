import logging.config
from logging_config import dict_config

logging.config.dictConfig(dict_config)

logger = logging.getLogger('logger_1')

logger.info("ASCII OK")
logger.error("Кириллица!")
logger.info("€ Euro")
