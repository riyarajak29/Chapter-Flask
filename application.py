from flask import Flask
app = Flask(__name__)

@app.route("/")
def index():
    return "Hello World"

@app.route("/Riya")
def index():
    return "Hello , Riya"

@app.route("/akruti")
def index():
    return "Hello, Akruti"