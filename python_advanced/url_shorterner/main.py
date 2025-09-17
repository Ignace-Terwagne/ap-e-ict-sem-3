from flask import Flask, render_template, request
import random
import string
app = Flask(__name__)

urls = {
    "abc123": "https://www.example.com",
    "def456": "https://www.anotherexample.com",
    "hij789": "https://www.somethingelse.com"

}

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
    while code in urls:
        code = generate_code()
    urls[code] = original_url

    if errors:
        return render_template("errors.html", errors=errors), 400
    return render_template("confirmation.html", short_url=f"http://localhost:5000/shorturl/{code}")

@app.get("/shorturl/<string:code>")
def retrieve_url(code : str):
    original_url = urls.get(code)
    if original_url:
        return {"original_url": original_url}
    else:
        return {"error": "alias bestaat niet"}, 404
if __name__ == "__main__":
    app.run(debug=True)
