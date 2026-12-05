import json
import os
import threading
from pathlib import Path

from flask import Flask, jsonify, request

DATA_FILE = Path(os.environ.get("DATA_FILE", "data/progress.json"))
lock = threading.Lock()

app = Flask(__name__, static_folder="static", static_url_path="")


def load():
    return json.loads(DATA_FILE.read_text("utf-8")) if DATA_FILE.exists() else {}


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/api/progress")
def get_progress():
    with lock:
        return jsonify(load())


# Body is the entry {status, assignees} of one feature, or null to reset it
@app.put("/api/progress/<feature_id>")
def put_progress(feature_id):
    entry = request.get_json()
    with lock:
        progress = load()
        if entry is None:
            progress.pop(feature_id, None)
        else:
            progress[feature_id] = entry
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text(json.dumps(progress, indent=1, ensure_ascii=False), "utf-8")
    return jsonify(progress)
