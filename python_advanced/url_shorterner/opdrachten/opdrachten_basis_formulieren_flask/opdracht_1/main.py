from flask import request, Flask, render_template

app = Flask(__name__)

gl_voornaam = ""
gl_familienaam = ""
@app.route("/", methods=['GET', 'POST'])
def root():
    global gl_voornaam, gl_familienaam
    error = ""
    if request.method == 'POST':
        gl_voornaam = request.form.get('voornaam')
        gl_familienaam = request.form.get('familienaam')
        print(f"Received: {gl_voornaam} {gl_familienaam}")
        if not gl_voornaam or not gl_familienaam:
            error = "Vul beide velden in."
        else:
            return {"message": "confirmation received"}
    if request.method == 'GET' or error:
        return render_template("root.html", error=error)
    
@app.route("/greet", methods=['GET'])        
def greet(voornaam=None, familienaam=None):
    voornaam = request.args.get('voornaam', gl_voornaam)
    familienaam = request.args.get('familienaam', gl_familienaam)
    if not voornaam or not familienaam:
        return "Vul eerst je naam in via het formulier op de hoofdpagina."
    return f"Hallo, {voornaam} {familienaam}!"


if __name__ == "__main__":
    app.run(debug=True)