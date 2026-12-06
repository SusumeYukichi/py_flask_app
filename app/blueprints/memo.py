from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..forms import InputForm
from ..models import Memo

memo_bp = Blueprint(
    "memo",
    __name__,
    url_prefix="/memo",
)

header_list = [
    "用語新規作成画面",
    "用語編集(更新)画面",
]

render_list = [
    "memo/new.html",
    "memo/edit.html",
]

user_message = [
    "用語新規作成",
    "用語編集",
    "用語削除",
]


@memo_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_index():
    form, memo = get_new_index()

    if form.validate_on_submit():
        db.session.add(memo)
        db.session.commit()

        flash(f"{user_message[0]} 成功")
        return redirect(url_for("main.lists"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        render_list[0],
        header_message=header_list[0],
        form=form,
    )


@memo_bp.route("/edit/<int:memo_id>", methods=["GET", "POST"])
@login_required
def edit_memo(memo_id):
    id, user_id = memo_id, current_user.id

    memos = db.select(Memo).where(
        Memo.id == id,
        Memo.user_id == user_id,
    )

    memo = db.first_or_404(memos)

    form = InputForm(obj=memo)

    if form.validate_on_submit():
        memo.input_date = form.input_date.data
        memo.subject = form.subject.data
        memo.category = form.category.data
        memo.content = form.content.data
        memo.level_radio = form.level_radio.data
        memo.close_date = form.close_date.data
        memo.select_category = form.select_category.data
        db.session.commit()
        flash(f"{user_message[1]} 成功")

        return redirect(url_for("main.lists"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        render_list[1],
        header_message=header_list[1],
        form=form,
    )


@memo_bp.route("/delete/<int:memo_id>", methods=["POST"])
@login_required
def delete_memo(memo_id):
    id, user_id = memo_id, current_user.id

    memos = db.select(Memo).where(
        Memo.id == id,
        Memo.user_id == user_id,
    )

    memo = db.first_or_404(memos)

    db.session.delete(memo)
    db.session.commit()
    flash(f"{user_message[2]} 成功")

    return redirect(url_for("main.lists"))


# ========================================
# 機能の集約
def get_new_index():
    form = InputForm()

    memo = Memo(
        input_date=form.input_date.data,
        subject=form.subject.data,
        category=form.category.data,
        content=form.content.data,
        level_radio=form.level_radio.data,
        close_date=form.close_date.data,
        select_category=form.select_category.data,
        user_id=current_user.id,
    )

    return form, memo
