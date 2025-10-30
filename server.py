from flask import Flask,render_template,request,redirect,url_for


app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/add')
def add():
    return render_template("add_posts.html")

@app.route('/about')
def about():
  return render_template("about.html")

@app.route('/login')
def login():
  return render_template("login.html")

@app.route('/register')
def register():
  return render_template("register.html")

@app.route('/contact')
def contact():
  return render_template("contact.html")


if __name__ =="__main__":
    app.run(debug=True)