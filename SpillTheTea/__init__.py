from flask import Flask
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from SpillTheTea.config import Config

login_manager = LoginManager()

load_dotenv(os.path.join(os.path.dirname(__file__),'.env'))
load_dotenv(os.path.join(os.path.dirname(__file__),'.env'))


db = SQLAlchemy()
bcrypt = Bcrypt()

login_manager.login_view = 'users.login'
login_manager.login_message_category = 'info'

mail = Mail()



def create_app(config_class = Config):
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    from SpillTheTea.users.routes import users
    from SpillTheTea.posts.routes import posts
    from SpillTheTea.main.routes import main
    from SpillTheTea.errors.handlers import errors

    app.register_blueprint(users)
    app.register_blueprint(posts)
    app.register_blueprint(main)
    app.register_blueprint(errors)

    return app
