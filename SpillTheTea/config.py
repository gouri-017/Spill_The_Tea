import os

package_dir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(package_dir,'database_file.db')
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{db_path}"
    MAIL_SERVER = "smtp.googlemail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get('EMAIL_USER')
    MAIL_PASSWORD = os.environ.get('EMAIL_PASS')
    PROFILE_PIC_PATH = os.path.join(BASE_DIR, 'static', 'profile_pics')