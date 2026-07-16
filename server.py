from flask import Flask, jsonify, request

app = Flask(__name__)

BLOCKED_KEYWORDS = [
    "odio",
    "violencia",
    "matar",
    "amenaza",
    "insulto",
    "racista",
]


@app.route("/moderate", methods=["POST"])
def moderate():
    try:
        data = request.get_json(silent=True)

        if not data or not isinstance(data.get("text"), str) or not data["text"].strip():
            return jsonify({"error": "text is required"}), 400

        text = data["text"].lower()

        for keyword in BLOCKED_KEYWORDS:
            if keyword in text:
                return jsonify({
                    "verdict": "blocked",
                    "confidence": 0.87,
                    "reason": f"blocked keyword: {keyword}",
                }), 200

        return jsonify({
            "verdict": "allowed",
            "confidence": 0.95,
            "reason": "no blocked content detected",
        }), 200

    except Exception:
        return jsonify({"error": "internal server error"}), 500


if __name__ == "__main__":
    print("Servidor escuchando en 0.0.0.0:8000")
    app.run(host="0.0.0.0", port=8000)
