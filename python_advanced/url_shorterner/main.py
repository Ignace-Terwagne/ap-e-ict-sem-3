from flask import Flask

app = Flask(__name__)

urls = {
    "abc123": "https://www.example.com",
    "def456": "https://www.anotherexample.com",
    "hij789": "https://www.somethingelse.com"

}
@app.get("/shorturl/<string:code>")
def retrieve_url(code : str):
    original_url = urls.get(code)
    if original_url:
        return {"original_url": original_url}
    else:
        return {"error": "alias bestaat niet"}, 404
if __name__ == "__main__":
    app.run(debug=True)
