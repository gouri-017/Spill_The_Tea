import secrets
import os
from PIL import Image
from SpillTheTea import app,db,bcrypt,mail
from flask_login import login_required,login_user,logout_user,current_user
from flask import render_template, request, redirect, url_for, flash,abort
from SpillTheTea.forms import RegistrationForm,LoginForm,UpdateAccountForm,PostForm,RequestResetForm,ResetPasswordForm
from SpillTheTea.user_models import User,Post
from flask_mail import Message

@app.route('/')
@app.route('/home')
def home():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(page=page, per_page=5)
    # print(User.query.all())
    return render_template("index.html",posts=posts)

@app.route('/add')
def add():
    return render_template("add_posts.html")

@app.route('/about')
def about():
  return render_template("about.html")


@app.route('/login',methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user,remember=form.remember.data)
            next_page = request.args.get('next')
            print(user)
            return redirect(next_page) if next_page else  redirect(url_for('home'))
        else:
            flash("Unsuccessful Log in! Check email or Password.",'danger')

    return render_template("login.html",form=form)

@app.route('/register',methods=['GET','POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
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

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))


def save_picture(form_picture):
    random_hex = secrets.token_hex(8)
    _ ,f_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex+f_ext
    picture_path = os.path.join(app.root_path,'static/profile_pics',picture_fn)
    output_size = (125,125)
    i = Image.open(form_picture)
    i.thumbnail(output_size)
    i.save(picture_path)
    return picture_fn

#  default user image still takes full space

@app.route('/account',methods=['POST',"GET"])
@login_required
def account():
    form = UpdateAccountForm()
    if form.validate_on_submit():
        if form.picture.data:
            if current_user.image_file != "default.jpg":
                os.remove(os.path.join(app.root_path,'static/profile_pics',current_user.image_file))
            picture_file = save_picture(form.picture.data)
            current_user.image_file = picture_file

        current_user.username = form.username.data
        current_user.email = form.email.data
        db.session.commit()
        flash("Your Account has been updated!",'success')
        return redirect(url_for('account'))
    elif request.method == "GET":
        form.username.data = current_user.username
        form.email.data = current_user.email
    image_file = url_for('static',filename='profile_pics/'+ current_user.image_file)
    return render_template('account.html',image_file=image_file,form=form)


@app.route('/post/new',methods=['POST',"GET"])
@login_required
def new_post():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data,content = form.content.data,author=current_user)
        db.session.add(post)
        db.session.commit()
        flash("post created",'success')
        return redirect(url_for('home'))
    return render_template('create_post.html',form=form,
                           legend='New Post')


@app.route('/post/<int:post_id>')
def post(post_id):
    # post = Post.query.get(post_id)
    post = Post.query.get_or_404(post_id)
    return render_template('post.html',post=post)

@app.route('/post/<int:post_id>/update',methods=['POST',"GET"])
@login_required
def update_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        abort(403)
    form = PostForm()
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        db.session.commit()
        flash("Your Post has been Updated!",'success')
        return redirect(url_for('post',post_id=post.id))
    if request.method == 'GET':
        form.title.data=post.title
        form.content.data=post.content
    return render_template('create_post.html',form=form,
                           legend='Update Post')

@app.route('/post/<int:post_id>/delete',methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        abort(403)
    db.session.delete(post)
    db.session.commit()
    flash("Post Deleted.",'success')
    return redirect(url_for('home'))

@app.route('/user/<string:username>')

def user_posts(username):
    page = request.args.get('page', 1, type=int)
    user  =User.query.filter_by(username=username).first_or_404()
    posts = Post.query.filter_by(author=user)\
        .order_by(Post.date_posted.desc())\
        .paginate(page=page, per_page=5)
    return render_template("user_posts.html",posts=posts, user=user)


def send_reset_email(user):
    token = user.get_reset_token()
    msg = Message('Password Reset request', sender= 'noreply@gmail.com',recipients=[user.email])
    msg.body=f'''' To reset your Password ,visit the following link:
    {url_for('reset_token', token = token,_external=True)}
If you did not make this request simply ignore this email and no changes will be Made.'''
    mail.send(msg)
    print(msg)

@app.route('/reset_password',methods=['POST','GET'])
def reset_request():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        send_reset_email(user)
        flash("An Email has been sent with the instructions to Reset your Password.",'info')
        return redirect(url_for('login'))
    return render_template("reset_request.html", title='Reset Password', form=form)


@app.route('/reset_password/<token>',methods=['POST','GET'])
def reset_token(token):
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    user = User.verify_reset_token(token)
    if user is None:
        flash("That is an Invalid or Expired Token.",'warning')
        return redirect(url_for('reset_request'))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user.password = hashed_pw
        db.session.commit()
        # print(user)
        flash("Your Password has been Updated!", 'success')
        return redirect(url_for('login'))

    return render_template("reset_token.html",form=form,title='Reset Password')

