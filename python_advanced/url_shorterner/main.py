from flask import Flask, render_template, request
import random
import string
from database import init_db
import crud
app = Flask(__name__)


def generate_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@app.get("/")
def root():
    return render_template("root.html")

@app.post("/shorturl")
def create_short_url():
    errors = []
    original_url = request.form.get("original_url")
    if not original_url:
        errors.append("geen url opgegeven")
    code = generate_code()
    while code in crud.get_codes():
        code = generate_code()
    crud.add_short_url(code, original_url)

    if errors:
        return render_template("errors.html", errors=errors), 400
    return render_template("confirmation.html", short_url=f"http://localhost:5000/shorturl/{code}")

@app.get("/shorturl/<string:code>")
def retrieve_url(code : str):
    original_url = crud.get_original_url(code)
    if original_url:
        return {"original_url": original_url}
    else:
        return {"error": "alias bestaat niet"}, 404

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
