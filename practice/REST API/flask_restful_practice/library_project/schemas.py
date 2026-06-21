from marshmallow import Schema, fields, validates, ValidationError


class CreateBookSchema(Schema):
    book_name = fields.String(required=True)
    author_id = fields.Integer(required=True)

    @validates('book_name')
    def validate_title(self, value, **kwargs):
        if len(value.strip()) < 2:
            raise ValidationError(
                "Название книги должно содержать минимум 2 символа"
            )

    @validates('author_id')
    def validate_author_id(self, value, **kwargs):
        if value <= 0:
            raise ValidationError(
                "id автора должен быть положительным"
            )


class UpdateBookSchema(Schema):
    new_book_name = fields.String(required=True)
    author_id = fields.Integer(required=True)
    new_author_id = fields.Integer(required=True)

    @validates('new_book_name')
    def validate_new_book_name(self, value, **kwargs):
        if len(value.strip()) < 2:
            raise ValidationError(
                "Название книги должно содержать минимум 2 символа"
            )

    @validates('author_id')
    def validate_author_id(self, value, **kwargs):
        if value <= 0:
            raise ValidationError(
                "id автора должен быть положительным"
            )

    @validates('new_author_id')
    def validate_new_author_id(self, value, **kwargs):
        if value <= 0:
            raise ValidationError(
                "id автора должен быть положительным"
            )


class CreateAuthorSchema(Schema):
    first_name = fields.String(required=True)
    last_name = fields.String(required=True)

    @validates("first_name")
    def validate_author_name(self, value, **kwargs):
        if len(value.strip()) < 2:
            raise ValidationError(
                "Имя автора должно содержать минимум 2 символа"
            )

    @validates("last_name")
    def validate_author_name(self, value, **kwargs):
        if len(value.strip()) < 2:
            raise ValidationError(
                "Фамилия автора должно содержать минимум 2 символа"
            )

