from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

latest = {
    "temperature": 0,
    "humidity": 0,
    "gas": 0,
    "timestamp": "-"
}

@app.route("/sensor", methods=["GET"])
def get_sensor():
    return jsonify(latest)

@app.route("/update", methods=["POST"])
def update_sensor():
    data = request.get_json()
    latest["temperature"] = data.get("temperature", 0)
    latest["humidity"] = data.get("humidity", 0)
    latest["gas"] = data.get("gas", 0)
    latest["timestamp"] = datetime.now().strftime("%H:%M:%S")
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    print("Running on http://127.0.0.1:5000")
    app.run(port=5000)