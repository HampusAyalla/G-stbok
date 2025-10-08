from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

FILNAMN = "text.txt" #Här allt ska sparas

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/skriv", methods=["POST"]) #Det här kommer ske när man klickar på skicka in
def skriv():
    namn = rquest.form.get("namn")
    meddelande = request.form.get("meddelande")

    tid = datetime.now().strftime("%Y-%m-%d %H:%M")

    if namn and meddelande:
        with open(FILNAMN, "a", encoding="utf-8") as f:
            f.write(f"{tid}|{namn}|{meddelande}\n")

    return redirect("/visa")

if __name__ == "__main__":

