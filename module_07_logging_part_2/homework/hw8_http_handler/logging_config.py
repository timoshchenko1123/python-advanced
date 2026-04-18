import logging
from logging import handlers


dict_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'HTTP': {
            'class': logging.handlers.HTTPHandler,
            'host': '127.0.0.1:5000',
            'url': '/collect_log',
            'method': 'POST'
        }
    },
    'loggers': {
        'orders_logger': {
            'level': 'DEBUG',
            'handlers': ['HTTP'],
            'propagate': False
        },
        'delivery_logger': {
            'level': 'DEBUG',
            'handlers': ['HTTP'],
            'propagate': False
        }
    }
}

