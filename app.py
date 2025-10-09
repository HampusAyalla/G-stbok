from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

FILNAMN = "text.txt"  # Här allt ska sparas

@app.route("/") #Själva startsidan
def index():
    return render_template("Index.html")


@app.route("/skriv", methods=["POST"]) #Det här händer när man klickar skicka in
def skriv():
    namn = request.form.get("namn") #Hämtar det som skrev
    meddelande = request.form.get("meddelande") #Hämtar det som skrev

    tid = datetime.now().strftime("%Y-%m-%d %H:%M")

    #Om man skrev namn och meddelande så läggs texten till längst ner
    if namn and meddelande:
        with open(FILNAMN, "a", encoding="utf-8") as f:
            f.write(f"{tid}|{namn}|{meddelande}\n")

    #Man blir skickad till sidan med alla inlägg
    return redirect("/inlagg")


@app.route("/inlagg")
def inlagg():
    text = [] #Här ska alla inlägg ligga från text.txt filen
    try: #Öppnar
        with open(FILNAMN, "r", encoding="utf-8") as f:
            for rad in f:
                tid, namn, meddelande = rad.strip().split("|") #Delar upp strukturen.
                text.append({"tid": tid, "namn": namn, "meddelande": meddelande}) #Lägger till inlägget 
    except FileNotFoundError: #Inget ska hända om det inte finns några inlägg
        pass

    return render_template("inlagg.html", text=text)


if __name__ == "__main__":
    app.run(debug=True)
