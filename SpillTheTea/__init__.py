from flask import Flask
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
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
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'
from SpillTheTea import routes
