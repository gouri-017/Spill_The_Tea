from SpillTheTea import app,db,bcrypt
from flask import render_template, request, redirect, url_for, flash
from SpillTheTea.forms import RegistrationForm,LoginForm
from SpillTheTea.user_models import User,Post

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/add')
def add():
    return render_template("add_posts.html")

@app.route('/about')
def about():
  return render_template("about.html")


@app.route('/login',methods=['GET','POST'])
def login():
    # if current_user.is_authenticated:
    #     return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            flash("yes user exists in the database")
            print(user)
        else:
            flash("no such user exists!")
    #     #     login_user(user,remember=form.remember.data)
    #     #     return redirect(url_for('home'))
    # else:
    #     flash("Unsuccessful Log in! Check email or Password.",'danger')
    return render_template("login.html",form=form)

@app.route('/register',methods=['GET','POST'])
def register():
    # if current_user.is_authenticated:
    #     return redirect(url_for('home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        # creating a new user here in the db
        user = User(username=form.username.data, email= form.email.data, password = hashed_pw)
        db.session.add(user)
        db.session.commit()
        print(user)
        flash("Account created you can now log in!",'success')
        return redirect(url_for('login'))

    return render_template("register.html",form=form)

@app.route('/contact',methods=['GET','POST'])
def contact():
#     if request.method == 'POST':
#         data = request.form
#         name = request.form.get('username')
#         telephone = data['telephone']
#         sending_email = data['email']
#         message = data['message']
#         users_message = f"Name:{name}\n Phone:{telephone}\n Message:{message}"
#         # send_email(sending_email, receiving_email,users_message)
#
#         return redirect(url_for('contact',form_submitted=True))
#
    return render_template("contact.html",form_submitted=False)

# @app.route('/logout')
# def logout():
#     logout_user()
#     return redirect(url_for('home'))
