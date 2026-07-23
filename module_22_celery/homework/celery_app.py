"""
В этом файле будут Celery-задачи
"""

from celery import Celery
from celery.schedules import crontab

from image import blur_image as process_image
from service_factory import GetService
from mail import send_email_newsletter


celery_app = Celery(
    'celery_app',
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


@celery_app.task
def blur_image(image_file: str):
    new_image = process_image(image_file)
    return f"Новый заблюренный файл - {new_image}"


@celery_app.task
def send_weekly_newsletter():
    with GetService() as service:
        subscribers = service.get_subscribers()
    
        subscribers = [(subscriber.email, subscriber.name) for subscriber in subscribers]
    for email, name in subscribers:
        send_email_newsletter(email, name)
    
    return f"отправлено сообщений: {len(subscribers)}"


celery_app.conf.beat_schedule = {
    "send-weekly-newsletter": {
        "task": "celery_app.send_weekly_newsletter",
        "schedule": crontab(day_of_week="monday", hour=9, minute=0)
    }
}
celery_app.conf.timezone = "Europe/Moscow"

