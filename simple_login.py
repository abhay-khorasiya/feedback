from flask import Flask, request, redirect, url_for, session, Response

app = Flask(__name__)
app.secret_key = "Abhi"  # Secret key for session management


# Login Page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username") 
        password = request.form.get("password")

        if username == "Abhay" and password == "123":
            session["username"] = username
            return redirect(url_for("welcome"))
        else:
            return Response(
                "Invalid username or password. Please try again.",
                mimetype="text/plain"
            )

    return """
    <h2>Login Page</h2>
    <form method="post">
        <label>Username:</label>
        <input type="text" name="username" required>
        <br><br>

        <label>Password:</label>
        <input type="password" name="password" required>
        <br><br>

        <input type="submit" value="Login">
    </form>
    """


# Welcome Page
@app.route("/welcome")
def welcome():
    if "username" in session:
        return f"""
        <h2>Welcome {session['username']} to the Flask App</h2>
        <a href="{url_for('logout')}">Logout</a>
        """
    return redirect(url_for("login"))


# Logout Page
@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)