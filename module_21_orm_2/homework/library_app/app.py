from flask import Flask

from routes.student_routes import students_bp
from routes.book_routes import books_bp
from routes.receiving_book_routes import receiving_books_bp
from routes.author_routes import authors_bp

from db.models.base import Base
from db.database import engine


def create_app():
    app = Flask(__name__)

    app.register_blueprint(students_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(receiving_books_bp)
    app.register_blueprint(authors_bp)

    return app


if __name__ == "__main__":
    app = create_app()
    Base.metadata.create_all(bind=engine)
    app.run(debug=True, port=5001)
