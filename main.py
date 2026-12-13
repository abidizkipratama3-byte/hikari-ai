
import os
import logging
from flask import Flask, request

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

VERIFY_TOKEN = os.environ.get(
    "VERIFY_TOKEN",
    ""
)

@app.route("/", methods=["GET"])
def home():
    return "HIKARI AI is online! 🌸", 200


@app.route("/webhook", methods=["GET"])
def verify_webhook():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200

    return "Verification failed", 403


@app.route("/webhook", methods=["POST"])
def receive_message():
    data = request.get_json(silent=True) or {}

    logging.info("Webhook received: %s", data)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port
    )
  
