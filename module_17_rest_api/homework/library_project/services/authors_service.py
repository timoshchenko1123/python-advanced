from exceptions import AuthorNotFoundError


class AuthorsService:
    def __init__(self, repo):
        self.repo = repo

    def exists_author_by_id(self, author_id):
        author_exists = self.repo.exists_author_by_id(
            author_id=author_id
        )

        if not author_exists:
            raise AuthorNotFoundError(author_id)

    def get_author_by_id(self, author_id):
        self.exists_author_by_id(author_id)

        author = self.repo.get_author_by_id(author_id)

        return dict(author)

    def add_author(self, first_name, last_name):
        author_id = self.repo.add_author(
            first_name=first_name.lower().strip(),
            last_name=last_name.lower().strip()
        )

        return {
            "author_id": author_id,
            "first_name": first_name,
            "last_name": last_name
        }

    def get_books_by_author_id(self, author_id):
        self.exists_author_by_id(author_id)

        books = self.repo.get_books_by_author_id(author_id)

        return [dict(book) for book in books]

    def delete_author_by_id(self, author_id):
        self.exists_author_by_id(author_id)

        self.repo.delete_author_by_id(author_id)

        return True