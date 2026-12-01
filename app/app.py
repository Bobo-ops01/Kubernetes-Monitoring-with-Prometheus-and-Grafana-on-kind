import os
import time

from flask import Flask, Response, g, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

REQUESTS = Counter(
    "flask_app_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"],
)
LATENCY = Histogram(
    "flask_app_request_duration_seconds",
    "Request latency in seconds",
    ["path"],
)


def route_label():
    return request.url_rule.rule if request.url_rule else "unmatched"


@app.before_request
def start_timer():
    g.start = time.perf_counter()


@app.after_request
def record_metrics(response):
    if request.path != "/metrics":
        LATENCY.labels(route_label()).observe(time.perf_counter() - g.start)
        REQUESTS.labels(request.method, route_label(), response.status_code).inc()
    return response


@app.get("/")
def index():
    return jsonify(
        message="Hello from Kubernetes on kind",
        version=os.environ.get("APP_VERSION", "dev"),
    )


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)
