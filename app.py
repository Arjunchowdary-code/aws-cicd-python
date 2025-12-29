from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(message="Hello! My AWS CI/CD pipeline works!")

@app.route("/health")
def health():
    return jsonify(status="ok")
