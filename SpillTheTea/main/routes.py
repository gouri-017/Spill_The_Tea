from flask import Blueprint, request,render_template,redirect,url_for,flash


from SpillTheTea.user_models import Post
from flask_login import login_required
from SpillTheTea.main.forms import ContactForm
main = Blueprint('main',__name__)

@main.route('/')
@main.route('/home')
def home():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(page=page, per_page=5)
    # print(User.query.all())
    return render_template("index.html",posts=posts)



@main.route('/about')
def about():
  return render_template("about.html")

# receiving_email = "12.testcase.12@gmail.com"
# own_password = 'blloptidhpdbrhjy'
# def send_email(sending_mail, receiving_mail,content):
#     with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
#         connection.starttls()
#         connection.login(user=sending_mail, password=own_password)
#         connection.sendmail(from_addr=sending_mail, to_addrs=receiving_mail,
#                             msg=f"Subject: Fan-Mail\n\n {content}")

@main.route('/contact',methods=['GET','POST'])
@login_required
def contact():
        form = ContactForm()
        if request.method == 'POST':
            if form.validate():
                users_message = f"Name:{form.username.data}\nEmail:{form.email.data}\nMessage:{form.message.data}"
                print(users_message)
                flash("Successfully sent your message.", "success")
            else:
                flash("Attempt Unsuccessful. Check email or Username.", 'danger')
            return redirect(url_for('main.contact'))

        return render_template("contact.html",form =form)
