from flask import Flask
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
login_manager = LoginManager()

load_dotenv(os.path.join(os.path.dirname(__file__),'.env'))
load_dotenv(os.path.join(os.path.dirname(__file__),'.env'))
package_dir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(package_dir,'database_file.db')

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('secretkey')
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager.init_app(app)
login_manager.login_view = 'users.login'
login_manager.login_message_category = 'info'
app.config['MAIL_SERVER'] = "smtp.googlemail.com"
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')
mail = Mail(app)

from SpillTheTea.users.routes import users
from SpillTheTea.posts.routes import posts
from SpillTheTea.main.routes import main

app.register_blueprint(users)
app.register_blueprint(posts)
app.register_blueprint(main)