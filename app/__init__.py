from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask 🚀"

@app.route("/route")
def route():
    return "this is another route"

@app.route("/routeTwo")
def routeTwo():
    return "this is another routeTasdasdwo"