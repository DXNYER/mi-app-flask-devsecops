import os
from flask import Flask, request, render_template_string
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def index():
    user_input = request.args.get("input", "Mundo")
    safe_input = escape(user_input)
    return render_template_string("<h1>Hola, {{ nombre }}!</h1>", nombre=safe_input)

if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    app.run(host=host, port=5000)
