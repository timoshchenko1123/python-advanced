from flask import Flask

from routes.students import students_bp
from routes.books import books_bp
from routes.receiving_books import receiving_books_bp
from db.models.base import Base
from db.database import engine


def create_app():
    app = Flask(__name__)

    app.register_blueprint(students_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(receiving_books_bp)

    return app


if __name__ == "__main__":
    app = create_app()
    Base.metadata.create_all(bind=engine)
    app.run(debug=True, port=5001)
