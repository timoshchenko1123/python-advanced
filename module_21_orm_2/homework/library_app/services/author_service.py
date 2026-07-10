from repositories.authors import AuthorsRepository
from db.models.author import Author
from exceptions import AuthorNotFoundError


class AuthorsService:
    def __init__(self, repo: AuthorsRepository):
        self.repo = repo

    def get_author_by_id(self, author_id: int) -> Author:
        author =  self.repo.get_author_by_id(author_id)
        if author is None:
            raise AuthorNotFoundError()
        return author