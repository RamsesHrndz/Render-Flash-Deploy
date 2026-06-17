from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Cambio el texto por uno mas insano"

if __name__ == "__main__":
    app.run()