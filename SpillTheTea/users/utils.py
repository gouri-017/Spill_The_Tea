import secrets
from PIL import Image
import os
from flask import url_for

from flask_mail import Message
from flask import current_app

from SpillTheTea import mail


def save_picture(form_picture):
    random_hex = secrets.token_hex(8)
    _ ,f_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex+f_ext
    picture_path = os.path.join(current_app.config['PROFILE_PIC_PATH'], picture_fn)
    output_size = (125,125)
    i = Image.open(form_picture)
    i.thumbnail(output_size)
    i.save(picture_path)
    return picture_fn

def send_reset_email(user):
    token = user.get_reset_token()
    msg = Message('Password Reset request', sender= 'noreply@gmail.com',recipients=[user.email])
    msg.body=f'''' To reset your Password ,visit the following link:
    {url_for('users.reset_token', token = token,_external=True)}
If you did not make this request simply ignore this email and no changes will be Made.'''
    mail.send(msg)
    print(msg)