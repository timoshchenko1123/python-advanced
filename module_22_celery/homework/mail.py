from email.message import EmailMessage
import smtplib
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart

from config import SMTP_HOST, SMTP_PORT, SMTP_PASSWORD, SMTP_USER


def send_email(order_id: str, receiver: str, filename: str):
    """
    Отправляет пользователю `receiver` письмо по заказу `order_id` с приложенным файлом `filename`

    Вы можете изменить логику работы данной функции
    """
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)

        email = MIMEMultipart()
        email['Subject'] = f'Изображения. Заказ №{order_id}'
        email['From'] = SMTP_USER
        email['To'] = receiver

        with open(filename, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())

        encoders.encode_base64(part)
        part.add_header(
            'Content-Disposition',
            f'attachment; filename={filename}'
        )
        email.attach(part)
        text = email.as_string()

        server.sendmail(SMTP_USER, receiver, text)


def send_email_newsletter(receiver_email: str, receiver_name: str):
    """отправить рассылку пользователю на email"""

    message = EmailMessage()
    message["Subject"] = "Новостная рассылка. Сервис размытия изображений."
    message["From"] = SMTP_USER
    message["To"] = receiver_email
    message.set_content(
        f"Здравствуйте, {receiver_name}!\n\n"
        "Напоминаем вам о нашем сервисе обработки изображений. "
        "Вы можете загрузить изображения, а мы применим к ним размытие.\n\n"
        "Спасибо, что пользуетесь сервисом!"
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(message)