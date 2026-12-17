from flask import Flask, request, jsonify
import secrets
import hashlib
import logging

app = Flask(__name__)

# Store active lab tokens in memory
active_tokens = {}

# Configure basic logging
logging.basicConfig(level=logging.INFO)


def fingerprint(token):
    return hashlib.sha256(token.encode()).hexdigest()[:8]


@app.route("/")
def home():
    return "Session Token Replay Lab is running!"


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    if data.get("username") != "student" or data.get("password") != "LabPass123!":
        return jsonify({"message": "Invalid credentials"}), 401

    token = secrets.token_urlsafe(32)
    active_tokens[token] = "student"

    logging.info("LOGIN_SUCCESS user=student token_id=%s", fingerprint(token))

    return jsonify({
        "message": "Login successful",
        "token": token
    })
@app.route("/dashboard")
def dashboard():
    auth = request.headers.get("Authorization", "")
    token = auth.removeprefix("Bearer ").strip()

    if token not in active_tokens:
        return jsonify({"message": "Invalid or revoked token"}), 401

    client = request.headers.get("X-Lab-Client", "unknown")

    logging.info(
        "TOKEN_ACCEPTED user=student client=%s token_id=%s",
        client,
        fingerprint(token)
    )

    return jsonify({
        "message": "Access granted",
        "user": active_tokens[token]
    })


@app.route("/revoke", methods=["POST"])
def revoke():
    data = request.get_json(silent=True) or {}
    token = data.get("token", "")

    if token not in active_tokens:
        return jsonify({"message": "Token not found"}), 404

    del active_tokens[token]

    logging.info("TOKEN_REVOKED token_id=%s", fingerprint(token))

    return jsonify({"message": "Token revoked successfully"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
