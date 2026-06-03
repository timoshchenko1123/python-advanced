from models.users import UserRepository


def main():
    with UserRepository('/Users/timoshchenko_pavel/PycharmProjects/python_advanced/practice/project/app.db') as repo:
        repo.create_db()


if __name__ == '__main__':
    main()