"""
Voice Assistant backend (Flask).

Exposes webhooks that ElevenLabs calls during a phone conversation:
  - GET  /history?phone=...   -> return everything saved for this caller
  - POST /save                -> store new context for this caller
  - GET  /list                -> (debug) view all saved conversations

Building step by step — see README. TODOs are my checklist.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# TODO Step 2: choose storage (start with a JSON file keyed by phone number)

@app.route("/history")
def history():
    # TODO Step 3: return saved history for request.args["phone"]
    return jsonify({"history": ""})

@app.route("/save", methods=["POST"])
def save():
    # TODO Step 4: persist request.json content under the caller's phone number
    return jsonify({"ok": True})

@app.route("/list")
def list_all():
    # TODO: return all saved conversations (debug view)
    return jsonify({})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
