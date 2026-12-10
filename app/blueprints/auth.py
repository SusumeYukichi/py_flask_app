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

# ======================================


@auth_bp.route("/register", methods=["GET", "POST"])
def get_register(header_message="アカウント作成画面", flash_message="アカウント登録"):
    form = SignUpForm()
    if form.validate_on_submit():
        username, password = form.username.data, form.password.data
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        flash(f"{flash_message} 成功\nようこそ {user.username} さん.")

        return redirect(url_for("main.main_page"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        "auth/register.html",
        header_message=header_message,
        form=form,
    )


# ======================================


@auth_bp.route("/login", methods=["GET", "POST"])
def get_login(header_message="ログイン画面", flash_message="ログイン"):
    form = LoginForm()
    if form.validate_on_submit():
        username, password = form.username.data, form.password.data

        user = db.session.scalar(
            db.select(User).filter_by(username=username),
        )

        if user is not None and user.check_password(password):
            login_user(user)
            flash(f"{flash_message} 成功")

            return redirect(url_for("main.main_page"))

        # Formバリデーション:True userのIF判定:False
        flash(f"{flash_message} 失敗\nユーザー名またはパスワードをご確認ください.")

    # GETまたはFormバリデーション:False
    return render_template(
        "auth/login.html",
        header_message=header_message,
        form=form,
    )


# ======================================


@auth_bp.route("/logout")
@login_required
def get_logout(flash_message="ログアウト"):
    logout_user()
    flash(f"{flash_message} 成功")

    return redirect(url_for("auth.get_login"))
