from flask import jsonify, request, Blueprint

from db.database import SessionLocal
from services.authors import AuthorsService
from repositories.authors import AuthorsRepository

from exceptions import AuthorNotFoundError


authors_bp = Blueprint('authors', __name__, url_prefix='/authors')


class GetService:

    def __enter__(self):
        self.db = SessionLocal()
        self.repo = AuthorsRepository(self.db)
        self.service = AuthorsService(self.repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()

@authors_bp.route("/<int:author_id>", methods=['GET'])
def get_author_by_id(author_id: int):
    with GetService() as service:
        try:
            author = service.get_author_by_id(author_id)
            return jsonify(author.to_dict())
        except AuthorNotFoundError:
            return jsonify({"message": "Автор не найден"}), 404