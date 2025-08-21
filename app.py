from flask import Flask, request, send_from_directory
import requests

app = Flask(__name__, static_url_path="", static_folder=".")

# 換成你的 Discord Webhook
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1408193721622859997/gjuVJTYT3eoTLPJJJ6mUHHVXEFWyY816WHKQMb0bwpc63-N1Jq6iaxQ7oHHa84xI03sN"

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    files = {"file": (file.filename, file.stream, file.mimetype)}
    requests.post(DISCORD_WEBHOOK, files=files)
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
