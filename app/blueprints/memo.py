from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..forms import InputForm
from ..models import Memo

# ======================================

memo_bp = Blueprint(
    "memo",
    __name__,
    url_prefix="/memo",
)


# ======================================


@memo_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_memo(header_message="用語新規作成画面", flash_message="用語作成"):
    form, memo = get_new_memo()

    if form.validate_on_submit():
        db.session.add(memo)
        db.session.commit()

        flash(f"{flash_message} 成功")
        return redirect(url_for("main.main_page"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        "memo/new.html",
        header_message=header_message,
        form=form,
    )


# ======================================


@memo_bp.route("/edit/<int:memo_id>", methods=["GET", "POST"])
@login_required
def edit_memo(memo_id, header_message="用語編集(更新)画面", flash_message="用語編集"):
    id = memo_id

    memos = db.select(Memo).where(Memo.id == id)

    memo = db.first_or_404(memos)

    form = InputForm(obj=memo)

    if form.validate_on_submit():
        memo.input_date = form.input_date.data
        memo.my_word = form.my_word.data
        memo.content = form.content.data
        db.session.commit()
        flash(f"{flash_message} 成功")

        return redirect(url_for("main.main_page"))

    # GETまたはPOST:バリデーションFalse
    return render_template(
        "memo/edit.html",
        header_message=header_message,
        form=form,
    )


# ======================================


@memo_bp.route("/delete/<int:memo_id>", methods=["POST"])
@login_required
def delete_memo(memo_id, flash_message="用語削除"):
    id = memo_id

    memos = db.select(Memo).where(Memo.id == id)

    memo = db.first_or_404(memos)

    db.session.delete(memo)
    db.session.commit()
    flash(f"{flash_message} 成功")

    return redirect(url_for("main.main_page"))


# ========================================
# 機能の集約
def get_new_memo():
    form = InputForm()

    memo = Memo(
        input_date=form.input_date.data,
        my_word=form.my_word.data,
        content=form.content.data,
        user_id=current_user.id,
    )

    return form, memo
