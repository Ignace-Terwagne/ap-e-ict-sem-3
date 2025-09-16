from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    with open("pagecontents.txt", "r") as file:
        contents = file.read().splitlines()
        return contents
    
if __name__ == "__main__":
    app.run(debug=True)
