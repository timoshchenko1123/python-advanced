
dict_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base': {
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'base'
        },
        'file': {
            'class': 'logging.FileHandler',
            'level': 'DEBUG',
            'formatter': 'base',
            'filename': 'app_logs.log',
            'mode': 'a'
        },
        'utils_timed': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'level': 'INFO',
            'formatter': 'base',
            'filename': 'utils.log',
            'when': 'H',
            'interval': 10,
            'backupCount': 5,
            'encoding': 'utf-8'
        }
    },
    'loggers': {
        'app_logger': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'utils_logger': {
            'handlers': ['utils_timed'],
            'level': 'DEBUG',
            'propagate': False
        }
    }
}

