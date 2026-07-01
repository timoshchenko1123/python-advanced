class ReceivingBooksService:
    def __init__(self, repo):
        self.repo = repo

    def give_book_to_student(self, data: dict):
        self.repo.give_book_to_student(
            book_id=data['book_id'],
            student_id=data['student_id']
        )

    def take_book_to_library(self, data: dict) -> bool:
        return self.repo.take_book_to_library(
            book_id=data['book_id'],
            student_id=data['student_id'])
