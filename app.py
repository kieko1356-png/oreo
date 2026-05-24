import os
from flask import Flask, request, jsonify

app = Flask(__name__)

data_sensor = {
    "suhu": 0,
    "fan": "OFF"
}

control = {
    "mode": "AUTO",
    "fan": 0
}

@app.route('/')
def home():
    return "Flask ESP32 Running!"

@app.route('/update', methods=['POST'])
def update():
    global data_sensor
    data = request.json
    data_sensor["suhu"] = data.get("suhu")
    data_sensor["fan"] = data.get("fan")
    return jsonify({"status": "ok"})

@app.route('/data', methods=['GET'])
def get_data():
    return jsonify(data_sensor)

@app.route('/control', methods=['GET'])
def get_control():
    return jsonify(control)

@app.route('/set', methods=['POST'])
def set_control():
    global control
    data = request.json
    control["mode"] = data.get("mode")
    control["fan"] = data.get("fan")
    return jsonify({"status": "updated"})

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))