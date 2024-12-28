from werkzeug.security import check_password_hash, generate_password_hash
from flask_login import UserMixin
from .. import db
import re
from .Model import Model


class User(db.Model, UserMixin, Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hashed = db.Column(db.String(150), nullable=False)

    def __init__(self, email, password_plaintext, bypass_pwd_check=False):
        self.email = email
        self.set_password(password_plaintext, bypass_pwd_check)

    def set_password(self, password_plaintext, bypass_pwd_check=False):
        if not password_plaintext:
            raise AssertionError("Password Missing")
        if not bypass_pwd_check:
            if len(password_plaintext) < 8 or len(password_plaintext) > 70:
                raise AssertionError(
                    "Password length must be between 8 and 50 characters")

            password_pattern = "^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$"

            if not re.match(password_pattern, password_plaintext):
                raise AssertionError(
                    'Password must contain at least 1 uppercase letter, 1 lowercase letter, 1 number and 1 special character')

        self.password_hashed = generate_password_hash(password_plaintext)

    def is_password_correct(self, password_plaintext):
        return check_password_hash(self.password_hashed, password_plaintext)
