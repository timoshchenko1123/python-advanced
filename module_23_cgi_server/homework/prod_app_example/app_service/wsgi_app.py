from typing import Any, Dict, List
from typing import Callable


class WSGIApplication:
    def __init__(self) -> None:
        self.registered_routes: List[Dict[str, Any]] = []


    def __call__(self, environ, start_response):
        request_path = environ["PATH_INFO"]

        try:
            endpoint_func, parameters = self._get_endpoint_and_parameters(request_path)
        except ValueError:
            result_body = '{"error": "404 Not Found"}'
            start_response("404 Not Found", [("Content-Type", "application/json")])
            return [result_body.encode("utf-8")]

        result_body = endpoint_func(**parameters)
        start_response("200 OK", [("Content-Type", "application/json")])
        return [result_body.encode("utf-8")]
        

    def route(self, route_path: str):
        """Декоратор с параметрами, принимает путь"""

        def decorator(func: Callable):
            """Декоратор, принимает декорируемую функцию"""
            
            self.registered_routes.append({
                "route_path": route_path,
                "handler": func
            })

            return func
        return decorator
    

    def _get_endpoint_and_parameters(self, request_path: str):
        """Возвращает ендпоинт и параметры по маршуту клиента, или выбрасывает ошибку"""

        for route in self.registered_routes:
            parameters = self._match_route(route["route_path"], request_path)
            if parameters is not None:
                return route["handler"], parameters
        
        raise ValueError("404 Not found, неправильный путь")


    def _match_route(self, route_path: str, request_path: str) -> Dict | None:
        """Находит нужный ендпоинт по маршруту клиента и достает параметры"""
        
        route_path_lst = route_path.strip('/').split('/')
        request_path_lst = request_path.strip('/').split('/')
        if len(route_path_lst) != len(request_path_lst):
            return None

        parameters = {}
        for route_part, request_part in zip(route_path_lst, request_path_lst):
            if route_part.startswith('<') and route_part.endswith('>'):
                param_name = route_part[1:-1]
                parameters[param_name] = request_part
            elif route_part != request_part:
                return None

        return parameters


    