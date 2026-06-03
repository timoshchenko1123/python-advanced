from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from flask_forms.book_forms import AddBookForm, AuthorBooks


def create_books_blueprint(books_service):
    """паттерн фабрика для создания блюпринта с передачей ему сервиса - app factory"""

    books_bp = Blueprint('books', __name__)

    @books_bp.route('/books/add_book/', methods=['GET', 'POST'])
    def add_book():
        form = AddBookForm()

        if form.validate_on_submit():
            try:
                books_service.add_book(
                    book_name=form.data['book_name'], book_author=form.data['book_author'])
                return redirect(url_for('books.get_all_books'))
            except Exception as e:
                return render_template('add_book.html', form=form, error=str(e))

        return render_template('add_book.html', form=form)


    @books_bp.route('/books/all_books/', methods=['GET'])
    def get_all_books():
        try:
            result = books_service.get_all_books()
            return render_template('index.html', books=result)
        except Exception as e:
            return render_template('index.html', books=None, error=str(e))


    @books_bp.route('/books/<book_name>/', methods=['GET'])
    def get_book_by_name(book_name):
        try:
            book = books_service.get_book_by_name(book_name)
            return render_template('book.html', book=book)
        except Exception as e:
            return render_template('book.html', book=None, error=str(e))


    @books_bp.route('/books/books_by_author/', methods=['GET', 'POST'])
    def get_all_books_by_the_author():
        form = AuthorBooks()

        if form.validate_on_submit():
            try:
                books = books_service.get_all_books_by_the_author(author_name=form.data['author_name'])
                return render_template('books_by_author.html', form=form, books=books)
            except Exception as e:
                return render_template('books_by_author.html', form=form, error=str(e))

        return render_template('books_by_author.html', form=form, books=None)




    return books_bp



