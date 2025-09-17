from flask import Flask, render_template, request

app = Flask(__name__)

@app.get("/")
def root():
    with open("pagecontents.txt") as f:
        contents = f.read()
    return render_template("./template.html", contents=contents)


if __name__ == "__main__":
    app.run(debug=True)
