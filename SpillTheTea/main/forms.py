
from flask_wtf import FlaskForm
from wtforms.fields.simple import TextAreaField
from wtforms.validators import DataRequired, Length, Email, ValidationError
from wtforms import StringField,SubmitField

from SpillTheTea.user_models import User

class ContactForm(FlaskForm):
    username = StringField(label='Username', validators=[DataRequired(),Length(min=5,max=20)])
    email = StringField(label='Email', validators=[DataRequired(),Email()])
    message = TextAreaField(label='Your Message', validators=[DataRequired()])
    send = SubmitField("Send")

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is None:
            raise ValidationError("No such user exists.")

    def validate_email(self,email):
        user = User.query.filter_by(email=email.data).first()
        if user is None:
            raise ValidationError("No such email Exists!")