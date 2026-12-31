class ClientNotFoundError(Exception):
    def __init__(self, message: str = "Клиент не найден") -> None:
        super().__init__(message)


class ClientCardNumberNotFoundError(Exception):
    def __init__(self, message: str = "Отуствует кредитная карта у клиента") -> None:
        super().__init__(message)


class ClientAlreadyExistsError(Exception):
    def __init__(self, message: str = "Этот клиент уже существует") -> None:
        super().__init__(message)


class ParkingNotFoundError(Exception):
    def __init__(self, message: str = "Парковочная зона не найдена") -> None:
        super().__init__(message)


class ParkingAlreadyExistsError(Exception):
    def __init__(self, message: str = "Этот паркинг уже существует") -> None:
        super().__init__(message)


class ParkingClosedError(Exception):
    def __init__(self, message: str = "Этот паркинг закрыт") -> None:
        super().__init__(message)


class NoFreePlacesError(Exception):
    def __init__(
        self, message: str = "Отсутствуют свободные места на парковке"
    ) -> None:
        super().__init__(message)


class ClientParkingNotFoundError(Exception):
    def __init__(self, message: str = "На данной парковке клиент не найден") -> None:
        super().__init__(message)


class ClientParkingAlreadyExistsError(Exception):
    def __init__(
        self, message: str = "Этот клиент уже припаркован на данной парковке"
    ) -> None:
        super().__init__(message)
