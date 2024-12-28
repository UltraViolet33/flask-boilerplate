from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_user, current_user, login_required, logout_user
from .forms import LoginForm
from .models.User import User

auth = Blueprint("auth", __name__)


def create_user():
    user = User('expenses@gmail.com', 'expenses', bypass_pwd_check=True)
    user.save()

@auth.route("/")
@login_required
def home():
    return render_template("home.html", user=current_user)


@auth.route("/login", methods=["GET", "POST"])
def login():
    # create_user()
    if current_user.is_authenticated:
        flash("Already logged in!  Redirecting to home page...")
        return redirect(url_for("auth.home"))

    form = LoginForm()

    if request.method == "POST" and form.validate_on_submit():
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.get_by_email(email)
        if user and user.is_password_correct(password):
            flash("Welcome !")
            login_user(user)
            return redirect(url_for("auth.home"))
        flash("Wrong credentials", category="error")

    return render_template("auth/login.html", form=form, user=current_user)


@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/login")