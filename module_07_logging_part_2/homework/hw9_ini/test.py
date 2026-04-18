import logging.config
import logging
import sys

from dict_config_version import dict_config


def test_ini():
    print("=== INI ===")
    logging.config.fileConfig('logging_conf.ini')
    logger = logging.getLogger('appLogger')
    logger.debug("Тест INI в файл")
    logger.warning('Тест warning INI в консоль и файл')
    logging.shutdown()

def test_dict():
    print("=== dictConfig ===")
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger('appLogger')
    logger.debug("Тест dictConfig в файл")
    logger.warning('Тест warning dictConfig в консоль и файл')
    logging.shutdown()

if __name__ == '__main__':
    test_ini()
    test_dict()
