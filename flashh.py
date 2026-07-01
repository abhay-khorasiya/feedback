from flask import Flask,render_template,request,url_for,redirect,flash

app = Flask(__name__)
app.secret_key = "Abhay"

@app.route("/",methods = ["POST","GET"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        if not name:
            flash("name not be empty")
            return redirect(url_for("form"))
        flash(f"Thanks{name}, Your feedback was saved")
        return redirect(url_for("thankyou"))
    return render_template("form.html")

@app.route("/thankyou")
def thankyou():
    return render_template("thankyou.html")

if __name__ == "__main__":
    app.run(debug=True) 