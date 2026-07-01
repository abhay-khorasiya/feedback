from flask import Flask,render_template

app = Flask("__name__")

@app.route("/")
def student_profile():
    return render_template(
        "profile.html",
        name = "Abhay",
        is_topper = True,
        sub = ["maths","science","history"]
    )

if __name__ == "__main__":
    app.run(debug=True)