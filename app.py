from flask import Flask, request, render_template_string
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def index():
    user_input = request.args.get("input", "Mundo")
    safe_input = escape(user_input)
    return render_template_string("<h1>Hola, {{ nombre }}!</h1>", nombre=safe_input)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
