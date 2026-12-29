import time
import random


from flask import Flask, jsonify, request
from celery import Celery, group


app = Flask(__name__)

celery = Celery(
    app.name,
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


CONTROL_CACHE_TTL = 10
control_cache = {
    "updated_at": 0,
    "data": None
}


@celery.task
def process_image(image_id: str):
    """обработка изображения"""

    time.sleep(random.randint(5, 15))
    return f"обработка image {image_id} завершена"


@app.route("/process_images", methods=["POST"])
def process_images():
    user_images = request.json.get("images")

    if user_images and isinstance(user_images, list):
        tasks_group = group(process_image.s(image) for image in user_images)

        result = tasks_group.apply_async()
        result.save()
        group_id = result.id
        
        return jsonify({f"message": f"номер группы {group_id}"}), 200
    else:
        return jsonify({"message": "неправильно переданы данные"}), 400


@app.route("/process_images/status/<string:group_id>", methods=["GET"])
def get_status(group_id: str):
    group_result = celery.GroupResult.restore(group_id)

    if group_result:
        # Если группа с таким ID существует,
        # возвращаем долю выполненных задач
        status = group_result.completed_count() / len(group_result)
        return jsonify({'status': status}), 200
    else:
        # Иначе возвращаем ошибку
        return jsonify({'error': 'Invalid group_id'}), 404


@app.route("/process_images/cancel/<string:group_id>", methods=["GET"])
def cancel_group_images(group_id: str):
    group_result = celery.GroupResult.restore(group_id)

    if group_result:
        # Если группа с таким ID существует,
        # возвращаем долю выполненных задач
        group_result.revoke()
        return jsonify({'message': 'группа отменена'}), 200
    else:
        # Иначе возвращаем ошибку
        return jsonify({'error': 'Invalid group_id'}), 404


@app.route("/process_images/group_result/<string:group_id>", methods=["GET"])
def get_tasks_results_in_group_results(group_id: str):
    group_result = celery.GroupResult.restore(group_id)

    if group_result:
        tasks_results = []
        for task_result in group_result.results:
            tasks_results.append({
                "task_id": task_result.id,
                "status": task_result.status,
                "ready": task_result.ready(),
                "successful": task_result.successful() if task_result.ready() else False,
                "result": task_result.result if task_result.ready() else None
            })

        return jsonify({
            "group_id": group_id,
            "completed": group_result.completed_count(),
            "total": len(group_result),
            "tasks_results": tasks_results
        }), 200
    else:
        return jsonify({'error': 'Invalid group_id'}), 404


@app.route("/process_images/control/<string:group_id>", methods=["GET"])
def group_control(group_id: str):
    now = time.time()
    if (
        control_cache is not None
        and now - control_cache["updated_at"] < CONTROL_CACHE_TTL
    ):
        return jsonify(control_cache["data"]), 200

    inspector = celery.control.inspect()
    data = {
        "active": inspector.active() or {},
        "reserved": inspector.reserved() or {},
        "scheduled": inspector.scheduled() or {},
        "active_queues": inspector.active_queues() or {},
        "stats": inspector.stats() or {}
    }

    control_cache["data"] = data
    control_cache["updated_at"] = now

    return jsonify(data), 200


if __name__ == "__main__":
    app.run(port=5001, debug=True)