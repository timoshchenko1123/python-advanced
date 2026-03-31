"""
В эндпоинт /registration добавьте все валидаторы, о которых говорилось в последнем видео:

1) email (текст, обязательно для заполнения, валидация формата);
2) phone (число, обязательно для заполнения, длина — десять символов, только положительные числа);
3) name (текст, обязательно для заполнения);
4) address (текст, обязательно для заполнения);
5) index (только числа, обязательно для заполнения);
6) comment (текст, необязательно для заполнения).
"""

from flask import Flask, request
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField
from wtforms.validators import Email, NumberRange, InputRequired, Length

from hw2_validators import number_length, NumberLength

app = Flask(__name__)


# class RegistrationForm(FlaskForm):
#     email = StringField(validators=[InputRequired(), Email()])
#     phone = StringField(validators=[
#         InputRequired(),
#         Length(min=10, max=10, message="Телефон — 10 символов")
#     ])
#     name = StringField(validators=[InputRequired()])
#     address = StringField(validators=[InputRequired()])
#     index = IntegerField(validators=[InputRequired()])
#     comment = StringField()

class RegistrationForm(FlaskForm):
    email = StringField(validators=[InputRequired(), Email()])
    phone = IntegerField(validators=[InputRequired(), NumberLength(min=10, max=10, message='номер должен быть в диапозоне от 10 до 10')])
    name = StringField(validators=[InputRequired()])
    address = StringField(validators=[InputRequired()])
    index = IntegerField(validators=[InputRequired()])
    comment = StringField()
#

@app.route("/registration", methods=["POST"])
def registration():
    form = RegistrationForm(request.form)

    if form.validate_on_submit():
        return (f"Вы успешно зарегистрировались! Ваши данные: <br>"
                f'Имя: {form.name.data}<br>'
                f'Телефон: {form.phone.data}<br>'
                f'Email: {form.email.data}<br>'
                f'Адрес: {form.address.data}', 200)

    return f"Некорректный ввод, {form.errors}", 400


if __name__ == "__main__":
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
