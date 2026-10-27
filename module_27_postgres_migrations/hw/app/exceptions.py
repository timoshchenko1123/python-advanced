class CoffeeNotFoundError(Exception):
    def __init__(self, message: str = "Кофе не найден") -> None:
        super().__init__(message)


class CountryNotFoundError(Exception):
    def __init__(self, message: str = "Страна не найдена") -> None:
        super().__init__(message)