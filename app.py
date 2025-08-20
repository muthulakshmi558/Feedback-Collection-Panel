from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory feedback storage
feedbacks = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/feedback", methods=["POST"])
def add_feedback():
    data = request.get_json()
    name = data.get("name")
    message = data.get("message")

    if not name or not message:
        return jsonify({"success": False, "message": "Both fields required"}), 400

    feedback = {"name": name, "message": message}
    feedbacks.append(feedback)
    return jsonify({"success": True, "message": "Feedback submitted!"})

@app.route("/api/feedbacks", methods=["GET"])
def get_feedbacks():
    return jsonify(feedbacks)

if __name__ == "__main__":
    app.run(debug=True)
