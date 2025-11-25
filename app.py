from flask import Flask, request, jsonify
import json
import time

app = Flask(__name__)

# ----------- Load database -----------


def load_data():
    with open("data.json", "r") as f:
        return json.load(f)

# ----------- Save to database --------


def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

# ----------- Root test route ----------


@app.route("/")
def home():
    return "AABO Backend Running!"

# ---------- Bracelet sends alert ----------


@app.route("/alert", methods=["POST"])
def alert():
    data = load_data()
    incoming = request.json
    message = incoming.get("message", "Unknown alert")
    timestamp = time.time()

    data["last_alert"] = {
        "message": message,
        "time": timestamp
    }

    save_data(data)
    return jsonify({"status": "Alert received!", "time": timestamp})

# ---------- App checks alert ----------


@app.route("/get-alert", methods=["GET"])
def get_alert():
    data = load_data()
    return jsonify(data.get("last_alert", {}))


if __name__ == "__main__":
    app.run(debug=True)
