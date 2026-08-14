from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")


@app.route("/")
def home():
    return jsonify({
        "application": "Kubernetes CI/CD Demo",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/ready")
def ready():
    try:
        connection = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        connection.close()

        return jsonify({
            "status": "ready",
            "database": "connected"
        }), 200

    except Exception as error:
        return jsonify({
            "status": "not ready",
            "database": "disconnected",
            "error": str(error)
        }), 503


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080
    )
