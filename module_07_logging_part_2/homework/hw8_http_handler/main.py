import logging.config

from logging_config import dict_config

logging.config.dictConfig(dict_config)

orders_logger = logging.getLogger('orders_logger')
delivery_logger = logging.getLogger('delivery_logger')

orders_logger.info('пользователь Дмитрий сделал заказ')
orders_logger.info('заказ Дмитрия: одобрен')
delivery_logger.info('доставка к Дмитрию: в пути')

