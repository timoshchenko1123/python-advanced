from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, Email, NumberRange, InputRequired

app = Flask(__name__)


class RegistrationForm(FlaskForm):
    name = StringField(validators=[DataRequired()])
    phone = IntegerField(validators=[DataRequired(), NumberRange(min=375000000000, max=375999999999)])
    email = StringField(validators=[DataRequired(), Email()])
    address = StringField(validators=[InputRequired()])
    index = StringField(validators=[DataRequired()])
    comment = StringField()


@app.route('/registration', methods=['POST'])
def registration():
    form = RegistrationForm()

    if form.validate_on_submit():
        phone = form.phone.data
        email = form.email.data
        address = form.address.data

        return (f'✅ Зарегистрирован:<br>'
                f'Имя: {form.name.data}<br>'
                f'Телефон: {phone}<br>'
                f'Email: {email}<br>'
                f'Адрес: {address}')

    return f'ошибка при валидации - {form.errors}', 400


if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
