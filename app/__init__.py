from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask 🚀"

@app.route("/route")
def home():
    return "this is another route"