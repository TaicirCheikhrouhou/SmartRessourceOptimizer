from flask import Flask, request, Response
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

# Metrics
REQUEST_COUNT = Counter('backend_requests_total', 'Total number of requests received')
CPU_LOAD = Gauge('backend_cpu_load', 'Simulated CPU load level')

@app.route("/simulate-load")
def simulate_load():
    level = request.args.get("level", default=1, type=int)
    REQUEST_COUNT.inc()
    CPU_LOAD.set(level)

    # Simulate CPU load (busy wait)
    start = time.time()
    while time.time() - start < level * 0.5:
        sum([i*i for i in range(10000)])

    return f"Processed load level {level}\n"

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
