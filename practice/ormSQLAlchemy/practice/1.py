# декларативный стиль предствления модели

from sqlalchemy import String, Integer, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from sqlalchemy.ext.hybrid import hybrid_property


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    age: Mapped[int]

    @hybrid_property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    

engine = create_engine('sqlite:///test.db', echo=True)
Base.metadata.create_all(engine)

with Session(engine) as session:
    # Session — это рабочая область для операций с БД.

    user_1 = User(first_name="Иван", last_name="Коваленко", age=22)
    user_2 = User(first_name="Карина", last_name="Шикеля", age=22)

    # session.add(user_1)
    # session.add(user_2)
    session.add_all([user_1, user_2])
    session.commit()

    users = session.scalars(select(User)).all()
    for user in users:
        print(user.id)
        print(user.full_name)  # гибридный атрибут
        print(user.age)
        print("-" * 20)










