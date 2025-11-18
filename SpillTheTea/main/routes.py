from flask import Blueprint, request,render_template
from SpillTheTea.user_models import Post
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



@main.route('/contact',methods=['GET','POST'])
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
#         return redirect(url_for('main.contact',form_submitted=True))
#
    return render_template("contact.html",form_submitted=False)
