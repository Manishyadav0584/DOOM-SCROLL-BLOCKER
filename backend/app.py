from flask import Flask, request, jsonify
from flask_cors import CORS
from agent import evaluate_session

app = Flask(__name__)

# ✅ Allow Chrome extension requests
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.json
        result = evaluate_session(data)
        return jsonify(result), 200
    except Exception as e:
        print("Server Error:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🚀 ML Server Running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)