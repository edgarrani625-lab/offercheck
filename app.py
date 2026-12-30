from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/analyze")
def analyze():
    message = request.get_json().get("message", "")
    # Temporary check; real rules and AI come next
    if "fee" in message.lower():
        return jsonify(result="High risk: it mentions a fee.")
    return jsonify(result="No fee mentioned. Full checks are not built yet.")

if __name__ == "__main__":
    app.run(debug=True)
