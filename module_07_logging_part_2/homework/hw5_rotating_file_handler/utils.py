import logging
from typing import Union, Callable
from operator import sub, mul, truediv, add

utils_logger = logging.getLogger('utils_logger')

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]

def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric]:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    utils_logger.info('the converter function is called')

    if not isinstance(value, str):
        utils_logger.exception("wrong operator type")
        raise ValueError("wrong operator type")

    if value not in OPERATORS:
        utils_logger.exception("wrong operator value")
        raise ValueError("wrong operator value")

    utils_logger.debug(f"convert string '{value}' to {OPERATORS[value]}")
    return OPERATORS[value]
