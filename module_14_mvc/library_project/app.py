from flask import Flask
import os
from dotenv import load_dotenv

from config import DB_PATH
from repositories.books_repo import BooksRepository
from services.books_service import BooksService
from routes.books_routes import create_books_blueprint

load_dotenv()


def create_app():
    app = Flask(__name__)

    books_repo = BooksRepository(DB_PATH)
    books_service = BooksService(books_repo)

    books_bp = create_books_blueprint(books_service)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.register_blueprint(books_bp)

    return app



if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)