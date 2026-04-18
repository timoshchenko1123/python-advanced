import sys

from logging_tree import printout
import logging.config
from logging_config import dict_config

logging.config.dictConfig(dict_config)

logger_1 = logging.getLogger('logger_1')
logger_2 = logging.getLogger('logger_2')

logger_1.info("Test app_logger")
logger_2.info("Test utils_logger")

with open('logging_tree.txt', 'w') as f:
    sys.stdout = f
    printout()
sys.stdout = sys.stdout
