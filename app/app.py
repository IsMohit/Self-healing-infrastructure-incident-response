import json
import logging
import os
import time
from datetime import datetime, timezone

from flask import Flask, jsonify, request
from prometheus_client import (
    Counter,
    Histogram,
    CONTENT_TYPE_LATEST,
    generate_latest,
)

app = Flask(__name__)

# Application configuration
APP_NAME = "self-healing-demo-api"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

# Prometheus metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of application requests",
    ["method", "endpoint", "status"],
)

REQUEST_DURATION = Histogram(
    "app_request_duration_seconds",
    "Application request duration in seconds",
    ["method", "endpoint"],
)

ERROR_COUNT = Counter(
    "app_errors_total",
    "Total number of application HTTP errors",
    ["endpoint", "status"],
)


def log_event(level, message, **kwargs):
    """Write structured JSON logs to stdout."""
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level,
        "message": message,
        **kwargs,
    }

    print(json.dumps(event), flush=True)


@app.before_request
def before_request():
    request.start_time = time.perf_counter()


@app.after_request
def after_request(response):
    # Exclude health and metrics endpoints from application metrics.
    ignored_paths = {"/metrics", "/health", "/ready"}

    if request.path not in ignored_paths:
        endpoint = request.url_rule.rule if request.url_rule else "unknown"
        method = request.method
        status = str(response.status_code)

        duration = time.perf_counter() - request.start_time

        REQUEST_COUNT.labels(
            method=method,
            endpoint=endpoint,
            status=status,
        ).inc()

        REQUEST_DURATION.labels(
            method=method,
            endpoint=endpoint,
        ).observe(duration)

        if response.status_code >= 500:
            ERROR_COUNT.labels(
                endpoint=endpoint,
                status=status,
            ).inc()

        log_event(
            "INFO",
            "HTTP request completed",
            method=method,
            endpoint=endpoint,
            status=response.status_code,
            duration_seconds=round(duration, 5),
        )

    return response


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Self-Healing Infrastructure Demo API",
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
    }), 200


@app.route("/ready", methods=["GET"])
def ready():
    return jsonify({
        "status": "ready",
    }), 200


@app.route("/metrics", methods=["GET"])
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST,
    }


@app.route("/work", methods=["GET"])
def work():
    try:
        iterations = int(request.args.get("iterations", 100000))
    except ValueError:
        return jsonify({"error": "iterations must be an integer"}), 400

    if not 1 <= iterations <= 1000000:
        return jsonify({
            "error": "iterations must be between 1 and 1000000"
        }), 400

    result = sum(i * i for i in range(iterations))

    return jsonify({
        "message": "Work completed",
        "iterations": iterations,
        "result": result,
    })


@app.route("/error", methods=["GET"])
def trigger_error():
    log_event(
        "ERROR",
        "Intentional test error triggered",
        endpoint="/error",
    )

    return jsonify({
        "status": "error",
        "message": "Intentional test error",
    }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
    )