
from SpillTheTea import app,db

# from flask_login import LoginManager,login_user,current_user,logout_user
from flask_login import UserMixin
# from flask_wtf import CSRFProtect


from flask_sqlalchemy import SQLAlchemy













# login_manager = LoginManager(app)




if __name__ =="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)