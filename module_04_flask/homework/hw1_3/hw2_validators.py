"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field, ValidationError


def number_length(min: int, max: int, message: Optional[str] = None):
    def _number_length(form: FlaskForm, field: Field):
        value_length = len(str(field.data)) if field.data is not None else 0
        if not (min <= value_length <= max):
            error_msg = message or f"Длина должна быть от {min} до {max} цифр"
            raise ValidationError(error_msg)
    return _number_length

class NumberLength:
    def __init__(self, min: int, max: int, message: Optional[str] = None):
        self._min = min
        self._max = max
        self._message = message

    def __call__(self, form: FlaskForm, field: Field):
        value_length = len(str(field.data)) if field.data is not None else 0
        if not (self._min <= value_length <= self._max):
            error_msg = self._message or f"Длина должна быть от {self._min} до {self._max} цифр"
            raise ValidationError(error_msg)
