from db.database import SessionLocal
from user_service import UserService
from user_repo import UserRepository


class GetService:
    def __enter__(self):
        self.db = SessionLocal()
        self.user_repo = UserRepository(self.db)
        self.user_service = UserService(self.user_repo)
        return self.user_service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()