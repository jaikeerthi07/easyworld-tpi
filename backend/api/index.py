import os
import sys
import traceback

# Ensure backend root is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def _init_app():
    try:
        from app import create_app
        return create_app()
    except Exception as e:
        from flask import Flask, jsonify
        fallback = Flask(__name__)
        _msg = str(e)
        _err = traceback.format_exc()

        @fallback.route("/", defaults={"path": ""})
        @fallback.route("/<path:path>")
        def startup_error(path):
            return jsonify({"error": _msg, "traceback": _err}), 500

        return fallback

app = _init_app()
