"""Задача 3. Многоуровневый обработчик
Что нужно сделать
Если логов много, неудобно смотреть большой файл с мешаниной записей. Наведём порядок.

Добавьте handler, который будет писать сообщения разных уровней в соответствующие файлы. Например, сообщения уровня debug попадут в файл calc_debug.log, а уровня error — в calc_error.log.

Не забудьте добавить инициализацию нового обработчика в функцию из предыдущей задачи.

Советы и рекомендации
Метод emit обработчика принимает в качестве аргумента объект типа LogRecord, который содержит всю необходимую информацию о логе.

Что оценивается
Обработчик направляет лог в соответствующий его уровню файл."""


import logging
import sys


class LevelFileHandler(logging.Handler):
    def __init__(self):
        super().__init__()

    def emit(self, record):
        message = self.format(record)
        try:
            if record.levelno == logging.DEBUG:
                with open('calc_debug.log', 'a', encoding='utf-8') as f:
                    f.write(message + '\n')
            elif record.levelno == logging.INFO:
                with open('calc_info.log', 'a', encoding='utf-8') as f:
                    f.write(message + '\n')
            elif record.levelno == logging.WARNING:
                with open('calc_warning.log', 'a', encoding='utf-8') as f:
                    f.write(message + '\n')
            elif record.levelno == logging.ERROR or record.levelno == logging.CRITICAL:
                with open('calc_error.log', 'a', encoding='utf-8') as f:
                    f.write(message + '\n')
        except Exception:
            self.handleError(record)


def get_logger(name):
    logger = logging.getLogger(name)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s')
    lvl_file_handler = LevelFileHandler()
    lvl_file_handler.setFormatter(formatter)
    logger.addHandler(lvl_file_handler)

    return logger

