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


# import os
# from dotenv import load_dotenv

# # Load .env from the project root (where server.py is located)
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# load_dotenv(os.path.join(BASE_DIR, '.env'))
# print("ENV FILE EXISTS:", os.path.exists(
#     os.path.join(BASE_DIR, '.env')
# ))
# print("SECRET KEY IN ENV:", bool(os.getenv("SECRET_KEY")))

# from flask import Flask
# from flask_bcrypt import Bcrypt
# from flask_sqlalchemy import SQLAlchemy
# from flask_login import LoginManager
# from flask_mail import Mail
# from SpillTheTea.config import Config

# login_manager = LoginManager()

# db = SQLAlchemy()
# bcrypt = Bcrypt()

# login_manager.login_view = 'users.login'
# login_manager.login_message_category = 'info'

# mail = Mail()


# def create_app(config_class=Config):
#     app = Flask(__name__)
#     app.config.from_object(config_class)
#     print("SECRET_KEY loaded:", bool(app.config.get("SECRET_KEY")))
#     print("SECRET_KEY type:", type(app.config.get("SECRET_KEY")))

#     db.init_app(app)
#     bcrypt.init_app(app)
#     login_manager.init_app(app)
#     mail.init_app(app)

#     from SpillTheTea.users.routes import users
#     from SpillTheTea.posts.routes import posts
#     from SpillTheTea.main.routes import main
#     from SpillTheTea.errors.handlers import errors

#     app.register_blueprint(users)
#     app.register_blueprint(posts)
#     app.register_blueprint(main)
#     app.register_blueprint(errors)

#     return app
