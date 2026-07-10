from db.database import SessionLocal

from db.models.author import Author


class AuthorsRepository:
    def __init__(self, session: SessionLocal):
        self.session = session

    def get_author_by_id(self, author_id: int) -> Author | None:
        return self.session.get(Author, author_id)
