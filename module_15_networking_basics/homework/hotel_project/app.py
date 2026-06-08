from flask import Flask, Blueprint

from models.room import Room
from repositories.rooms_repo import RoomsRepository
from config import DB_PATH
from services.rooms_service import RoomsService
from routes.rooms_routes import create_rooms_bp


def create_app():
    """Фабрика для создания блюпринта с передачей ему сервисы - app factory"""

    app = Flask(__name__)

    rooms_repo = RoomsRepository(DB_PATH)
    rooms_service = RoomsService(rooms_repo)

    rooms_bp = create_rooms_bp(rooms_service)
    app.register_blueprint(rooms_bp)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(port=5001, debug=True)




