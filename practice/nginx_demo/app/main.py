from flask import Flask, jsonify
import sentry_sdk


sentry_sdk.init(
    dsn="https://d82a762421bcaef9fb4aba57b41d0ebe@o4511862967042048.ingest.de.sentry.io/4511863030939728",
    # Add data like request headers and IP for users,
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
    # Enable sending logs to Sentry
    enable_logs=True,
    # Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for tracing.
    traces_sample_rate=1.0,
    # Set profile_session_sample_rate to 1.0 to profile 100%
    # of profile sessions.
    profile_session_sample_rate=1.0,
    # Set profile_lifecycle to "trace" to automatically
    # run the profiler on when there is an active transaction
    profile_lifecycle="trace",
)


app = Flask(__name__)


@app.route("/api/health")
def health_check():
    return jsonify({"status": "ok"}), 200

@app.route("/api/users")
def get_users():
    return jsonify({
        "users": [
            {"id": 1, "name": "Pavel"},
            {"id": 2, "name": "Anna"},
        ]
    }), 200

@app.route("/api/hello/<string:username>")
def say_hello(username: str):
    raise ValueError()
    # return jsonify({"status": f"ok, hello {username}"}), 200


# if __name__ == "__main__":
#     app.run(debug=True, port=5001)