from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")
        if token == "MY_SECRET_TOKEN":
            return challenge
        return "Verification failed", 403
    
    if request.method == "POST":
        print("Message received!")
        return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000)
  
