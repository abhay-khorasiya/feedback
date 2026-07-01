from flask import Flask , request
 
app = Flask(__name__) 
@app.route('/')
def home():
    return "Hello, World!"

@app.route("/about")
def about():
    return "This is the about page."

@app.route("/contact")
def contact():
    return "This is the contact page."

@app.route("/submit", methods = ["GET", "POST"])
def submit():
    if request.method == "POST":
        return "You send Data"
    else:
        return "You are only viewing the form"
    
if __name__ == "__main__":
    app.run(debug=True)
    