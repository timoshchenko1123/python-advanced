from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics


app = Flask(__name__)

# Создаём метрики
metrics = PrometheusMetrics(app)
# Счётчик запросов по статусу ответа
counter = metrics.counter(
    'endpoint_requests_total',
    'Счётчик запросов к эндпоинту',
    labels={'status': lambda r: r.status_code}
)

@app.route('/hello')
@counter
def hello(): 
  return jsonify(message="Hello, Prometheus!"), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)



