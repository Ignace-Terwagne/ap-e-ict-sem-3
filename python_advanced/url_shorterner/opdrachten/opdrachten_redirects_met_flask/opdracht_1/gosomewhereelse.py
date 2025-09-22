from flask import Flask, redirect

app = Flask(__name__)

@app.route('/')
def go_somewhere_else():
    return redirect("https://www.ap.be")

if __name__ == "__main__":
    app.run(debug=True)
