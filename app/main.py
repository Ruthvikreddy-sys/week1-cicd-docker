import os
import socket
from flask import Flask, jsonify, request

APP_VERSION = os.getenv("APP_VERSION", "dev")


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(message="Namaste!!", version=APP_VERSION, host=socket.gethostname())

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    @app.get("/api/greet")
    def greet():
        name = request.args.get("name", "world")
        return jsonify(greeting=f"Hello, {name}!")
    @app.get("/version")
    def version():
        return jsonify(version=APP_VERSION)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)