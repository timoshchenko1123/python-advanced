"""
В этом файле будет ваше Flask-приложение
"""
from flask import Flask, request, jsonify

from celery_app import celery_app, blur_image as blur_image_task
from db.base_model import Base
from db.database import engine
from image import blur_images as create_blur_images_group
from service_factory import GetService


app = Flask(__name__)

ALLOWED_EMAIL_DOMAINS = ("@mail.ru", "@gmail.com")


@app.route("/images", methods=["POST"])
def blur_images():
    uploaded_files = request.files.getlist("images")
    if not uploaded_files:
        return jsonify({"error": "Изображения не переданы"}), 400

    try:
        result = create_blur_images_group(uploaded_files, blur_image_task)
        return jsonify({"group_id": result.id}), 202
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/images/status/<string:group_id>", methods=["GET"])
def get_status_by_group_id(group_id: str):
    group_result = celery_app.GroupResult.restore(group_id)
    if group_result:
        status = group_result.completed_count() / len(group_result)
        return jsonify({'progress': status}), 200
    else:
        return jsonify({'error': 'Неверный group_id'}), 404


@app.route("/subscribe", methods=["POST"])
def subscribe_user_to_the_newsletter():
    """Подписать пользователя на рассылку"""

    request_data = request.get_json(silent=True) or {}
    user_name = request_data.get("user_name")
    user_email = request_data.get("user_email")

    if not isinstance(user_name, str) or not user_name:
        return jsonify({"error": "Неправильно переданы данные. Отсутствует имя пользователя"}), 400
    elif not isinstance(user_email, str) or not user_email.endswith(ALLOWED_EMAIL_DOMAINS):
        return jsonify({"error": "Передайте user_email (@gmail.com, @mail.ru)"}), 400

    try:
        with GetService() as service:
            user = service.subscribe_user_to_the_newsletter(user_name, user_email)
            return jsonify({
                "message": "подписка на рассылку успешно оформлена",
                "Данные пользователя": user.to_dict()
                })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/unsubscribe", methods=["PUT"])
def unsubscribe_user_to_the_newsletter():
    """Отписать пользователя от рассылки"""

    request_data = request.get_json(silent=True) or {}
    user_email = request_data.get("user_email")

    if not isinstance(user_email, str) or not user_email.endswith(ALLOWED_EMAIL_DOMAINS):
        return jsonify({"error": "Неправильно переданы данные. Передайте user_email (@gmail.com, @mail.ru)"}), 400

    try:
        with GetService() as service:
            user = service.unsubscribe_user_to_the_newsletter(user_email)
            return jsonify({
                "message": "подписка на рассылку успешно отменена",
                "Данные пользователя": user.to_dict()
                })
    except ValueError as e:
        return jsonify({"error": str(e)}), 404






if __name__ == "__main__":
    Base.metadata.create_all(engine)
    app.run(port=5001, debug=True) 