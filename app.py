from flask import Flask, render_template, request
import random

app = Flask(__name__)
odgovori=["da","ne","sybau","kk nej js vem"]

@app.route("/", methods = ["GET"])
def index():
    return render_template("index.html")


@app.route("/8-kugla", methods = ["POST"])
def osem_kugla():
    tmp = dict(request.form)
    ime1 = tmp.get("ime1")
    if "ljubezen" in ime1:
        r="Kupi raje GPU."
    if "vikend" in ime1:
        r="Tik Tok all day."
    if "denar" in ime1:
        r="burek only."
    if "profesor" in ime1:
        r="F speedrun."
    if ime1[len(ime1)-1]=="!":
        r="Ne Kriči."
    else:
        r = odgovori[random.randint(0,3)]
    return render_template("index.html", rezultat = r)



app.run(debug= True)
