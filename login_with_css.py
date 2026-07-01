from flask import Flask, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "Abhi"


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
            return """
            <!DOCTYPE html>
            <html> 
            <head>
                <title>Login Failed</title>
                <style>
                    body{
                        font-family: Arial, sans-serif;
                        background: linear-gradient(135deg, #ff416c, #ff4b2b);
                        display:flex;
                        justify-content:center;
                        align-items:center;
                        height:100vh;
                        margin:0;
                    }
                    .container{
                        background:white;
                        padding:30px;
                        border-radius:15px;
                        box-shadow:0 10px 25px rgba(0,0,0,0.2);
                        text-align:center;
                    }
                    h2{
                        color:#e74c3c;
                    }
                    a{
                        display:inline-block;
                        margin-top:15px;
                        text-decoration:none;
                        background:#3498db;
                        color:white;
                        padding:10px 20px;
                        border-radius:8px;
                        transition:0.3s;
                    }
                    a:hover{
                        background:#2980b9;
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <h2>❌ Invalid Username or Password</h2>
                    <p>Please try again.</p>
                    <a href="/">⬅ Back to Login</a>
                </div>
            </body>
            </html>
            """

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask Login</title>
        <style>
            *{
                margin:0;
                padding:0;
                box-sizing:border-box;
                font-family:'Segoe UI', sans-serif;
            }

            body{
                height:100vh;
                display:flex;
                justify-content:center;
                align-items:center;
                background:linear-gradient(135deg,#667eea,#764ba2);
            }

            .login-box{
                width:380px;
                background:white;
                padding:40px;
                border-radius:20px;
                box-shadow:0 15px 35px rgba(0,0,0,0.2);
                text-align:center;
            }

            .login-box h1{
                margin-bottom:25px;
                color:#333;
            }

            .input-box{
                margin-bottom:20px;
            }

            .input-box input{
                width:100%;
                padding:12px;
                border:2px solid #ddd;
                border-radius:10px;
                outline:none;
                font-size:16px;
                transition:0.3s;
            }

            .input-box input:focus{
                border-color:#667eea;
            }

            .btn{
                width:100%;
                padding:12px;
                border:none;
                border-radius:10px;
                background:#667eea;
                color:white;
                font-size:16px;
                cursor:pointer;
                transition:0.3s;
            }

            .btn:hover{
                background:#5a67d8;
            }

            .footer{
                margin-top:15px;
                color:#777;
                font-size:14px;
            }
        </style>
    </head>
    <body>

        <div class="login-box">
            <h1>🔐 Login</h1>

            <form method="POST">
                <div class="input-box">
                    <input type="text" name="username" placeholder="Enter Username" required>
                </div>

                <div class="input-box">
                    <input type="password" name="password" placeholder="Enter Password" required>
                </div>

                <button class="btn" type="submit">Login</button>
            </form>

            <div class="footer">
                Flask Login System
            </div>
        </div>

    </body>
    </html>
    """


# Welcome Page
@app.route("/welcome")
def welcome():
    if "username" not in session:
        return redirect(url_for("login"))

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Welcome</title>
        <style>
            body{{
                margin:0;
                font-family:Arial,sans-serif;
                background:linear-gradient(135deg,#43cea2,#185a9d);
                height:100vh;
                display:flex;
                justify-content:center;
                align-items:center;
            }}

            .card{{
                background:white;
                padding:40px;
                border-radius:20px;
                text-align:center;
                box-shadow:0 15px 35px rgba(0,0,0,0.2);
            }}

            h1{{
                color:#333;
                margin-bottom:15px;
            }}

            p{{
                color:#555;
                font-size:18px;
            }}

            a{{
                display:inline-block;
                margin-top:20px;
                text-decoration:none;
                background:#e74c3c;
                color:white;
                padding:12px 25px;
                border-radius:10px;
                transition:0.3s;
            }}

            a:hover{{
                background:#c0392b;
            }}
        </style>
    </head>
    <body>

        <div class="card">
            <h1>🎉 Welcome, {session['username']}!</h1>
            <p>You have successfully logged in.</p>
            <a href="{url_for('logout')}">Logout</a>
        </div>

    </body>
    </html>
    """


# Logout
@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)