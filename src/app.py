import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello DevSecOps!"

if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    app.run(host=host, port=5000)
