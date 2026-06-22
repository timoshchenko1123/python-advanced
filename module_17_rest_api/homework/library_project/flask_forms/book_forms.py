from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length


class AddBookForm(FlaskForm):
    book_name = StringField('Название книги', validators=[DataRequired(message='название книги - обязательно'),
                                                          Length(min=2, max=100, message='длинна названия от 2 до 100 символов')])

    book_author = StringField('Имя Автора', validators=[DataRequired(message='Имя автора - обязательно'),
                                                        Length(min=2, max=100, message='длинна названия от 2 до 100 символов')])


class AuthorBooks(FlaskForm):
    author_name = StringField('Имя Автора', validators=[DataRequired(message='Имя автора - обязательно'),
                                                        Length(min=2, max=100,
                                                               message='длинна названия от 2 до 100 символов')])