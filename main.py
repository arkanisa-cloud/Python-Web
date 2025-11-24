from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    web_tittle = "Halaman Home"
    return render_template("home.html", web_tittle= web_tittle)

@app.route("/about")
def about():
    web_tittle = "Halaman About"
    return render_template ("about.html", web_tittle= web_tittle)

@app.route("/usia", methods = ["GET", "POST"])
def cek_usia(): 
    if request.method == "POST": 
        print(request.form["tahun_lahir"])
    return render_template("cek_usia.html")

if __name__ == "__main__":
    app.run(debug=True)
    