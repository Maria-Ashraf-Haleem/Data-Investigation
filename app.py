
from flask import Flask, render_template, jsonify

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "application": "Data Investigation",
        "message": "Application is running"
    })

if __name__ == "__main__":
    app.run(debug=True)