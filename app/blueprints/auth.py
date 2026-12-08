from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import login_required, login_user, logout_user

from ..extensions import db
from ..forms import LoginForm, SignUpForm
from ..models import User

# ======================================

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
)

header_list = [
    "アカウント作成画面",
    "ログイン画面",
]

render_list = [
    "auth/register.html",
    "auth/login.html",
]

user_message = [
    "アカウント登録",
    "ログイン",
    "ログアウト",
]

# ======================================


@auth_bp.route("/register", methods=["GET", "POST"])
def get_register():
    form = SignUpForm()
    if form.validate_on_submit():
        username, password = form.username.data, form.password.data
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        flash(f"ようこそ {user.username} さん.")
        flash(f"{user_message[0]} 成功")

        return redirect(url_for("main.main_page"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        render_list[0],
        header_message=header_list[0],
        form=form,
    )


# ======================================


@auth_bp.route("/login", methods=["GET", "POST"])
def get_login():
    form = LoginForm()
    if form.validate_on_submit():
        username, password = form.username.data, form.password.data
        user = db.session.scalar(
            db.select(User).filter_by(username=username),
        )

        if user is not None and user.check_password(password):
            login_user(user)
            flash(f"{user_message[1]} 成功")

            return redirect(url_for("main.main_page"))

        # Formバリデーション:True userのIF判定:False
        flash(f"{user_message[1]} 認証エラー")
        flash("ユーザー名またはパスワードをご確認ください.")

    # GETまたはFormバリデーション:False
    return render_template(
        render_list[1],
        header_message=header_list[1],
        form=form,
    )


# ======================================


@auth_bp.route("/logout")
@login_required
def get_logout():
    logout_user()
    flash(f"{user_message[2]} 成功")

    return redirect(url_for("auth.get_login"))
