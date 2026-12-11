"""Optional Flask server (for PythonAnywhere / any Python host).
Render can serve the site as a static site with render.yaml, so this file is not required there."""
import os
from flask import Flask, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=BASE, static_url_path="")

@app.route("/")
def home():
    return send_from_directory(BASE, "index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
