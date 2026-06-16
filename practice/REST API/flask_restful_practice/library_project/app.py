from flask import Flask
from flask_restful import Api

from resources.books_resource import BookListResource, BookResource
from exceptions import BookNotFoundError, DuplicateBookError



def create_app():
    app = Flask(__name__)
    api = Api(app)

    api.add_resource(BookListResource, '/api/v1/books')
    api.add_resource(BookResource, '/api/v1/books/<int:book_id>')

    @app.errorhandler(BookNotFoundError)
    def handle_book_not_found(error):
        return {
            "message": "Книга не найдена"
        }, 404

    @app.errorhandler(DuplicateBookError)
    def handle_dublicate_book(error):
        return {
        "message": str(error)
    }, 409

    return app



if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)