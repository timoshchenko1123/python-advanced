import time
import json

from wsgi_app import WSGIApplication

app = WSGIApplication()


@app.route("/api/hello")
def say_hello():
    return json.dumps({"response": "Hello, world!"}, indent=4)

@app.route("/api/hello/<name>")
def say_hello_with_name(name: str):
    return json.dumps({"response": f"Hello, {name}!"}, indent=4)

@app.route("/api/users")
def get_users():
    return json.dumps({
        "users": [
            {"id": 1, "name": "Pavel"},
            {"id": 2, "name": "Anna"},
        ]
    })

@app.route('/api/long_task')
def long_task():
    time.sleep(50)
    return json.dumps("message: 'We did it!")