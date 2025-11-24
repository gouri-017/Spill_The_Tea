

from flask import Blueprint, render_template, url_for, flash, request, redirect, current_app
from flask_login import login_required,login_user,logout_user,current_user
from SpillTheTea import db,bcrypt
from SpillTheTea.user_models import User,Post
from SpillTheTea.users.forms import RegistrationForm,RequestResetForm,ResetPasswordForm,UpdateAccountForm,LoginForm
from SpillTheTea.users.utils import send_reset_email,save_picture
import os

users = Blueprint('users',__name__)

@users.route('/login',methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user,remember=form.remember.data)
            next_page = request.args.get('next')
            print(user)
            return redirect(next_page) if next_page else  redirect(url_for('main.home'))
        else:
            flash("Unsuccessful Log in! Check email or Password.",'danger')

    return render_template("login.html",form=form)

@users.route('/register',methods=['GET','POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        # creating a new user here in the db
        user = User(username=form.username.data, email= form.email.data, password = hashed_pw)
        db.session.add(user)
        db.session.commit()
        print(user)
        flash("Account created you can now log in!",'success')
        return redirect(url_for('users.login'))

    return render_template("register.html",form=form)


@users.route('/logout',methods=['POST','GET'])
def logout():
    logout_user()
    return redirect(url_for('main.home'))

@users.route('/account',methods=['POST',"GET"])
@login_required
def account():
    form = UpdateAccountForm()
    if form.validate_on_submit():
        if form.picture.data:
            if current_user.image_file != "default.jpg":
                old_pic_path = os.path.join(
                    current_app.root_path,
                    'static',
                    'profile_pics',
                    current_user.image_file
                )
                if os.path.exists(old_pic_path):
                    os.remove(old_pic_path)

            picture_file = save_picture(form.picture.data)
            current_user.image_file = picture_file

        current_user.username = form.username.data
        current_user.email = form.email.data
        db.session.commit()
        flash("Your Account has been updated!",'success')
        return redirect(url_for('users.account'))
    elif request.method == "GET":
        form.username.data = current_user.username
        form.email.data = current_user.email
    image_file = url_for('static',filename='profile_pics/'+ current_user.image_file)
    return render_template('account.html',image_file=image_file,form=form)

@users.route('/user/<string:username>')
def user_posts(username):
    page = request.args.get('page', 1, type=int)
    user  =User.query.filter_by(username=username).first_or_404()
    posts = Post.query.filter_by(author=user)\
        .order_by(Post.date_posted.desc())\
        .paginate(page=page, per_page=2)
    return render_template("user_posts.html",posts=posts, user=user)

@users.route('/reset_password',methods=['POST','GET'])
def reset_request():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        send_reset_email(user)
        flash("An Email has been sent with the instructions to Reset your Password.",'info')
        return redirect(url_for('users.login'))
    return render_template("reset_request.html", title='Reset Password', form=form)


@users.route('/reset_password/<token>',methods=['POST','GET'])
def reset_token(token):
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    user = User.verify_reset_token(token)
    if user is None:
        flash("That is an Invalid or Expired Token.",'warning')
        return redirect(url_for('users.reset_request'))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user.password = hashed_pw
        db.session.commit()
        # print(user)
        flash("Your Password has been Updated!", 'success')
        return redirect(url_for('users.login'))

    return render_template("reset_token.html",form=form,title='Reset Password')

