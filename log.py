from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username")
    password = request.form.get("password")
    
    # if username == "Abhay" and password == "12345":
    #     return render_template("welcome.html", username=username)

    valid_username = {
        "Abhay": "12345",
        "admin": "123",
        "darshan": "dar"
    }
    if username in valid_username and password == valid_username[username]:
        return render_template("welcome.html", username=username)
    else:
        return "Invalid username or password"
    

if __name__ == "__main__":
    app.run(debug=True)