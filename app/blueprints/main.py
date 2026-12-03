from flask import Blueprint, render_template
from flask_login import current_user, login_required

from ..extensions import db
from ..forms import InputForm
from ..models import Memo
from ..services import (
    get_categories,
    get_count_memo_number,
    get_memo_table,
    text_processing,
)

# url_prefix不要:('/')
main_bp = Blueprint(
    "main",
    __name__,
)

header_list = [
    "トップページ画面",
    ".txt表示画面",
    "用語管理画面",
    "用語確認画面",
    "用語削除画面",
]

render_list = [
    "main/index.html",
    "text_processing/input.html",
    "memo/lists.html",
    "memo/details.html",
    "memo/delete.html",
]


@main_bp.route("/")
def index():

    return render_template(
        render_list[0],
        header_message=header_list[0],
    )


@main_bp.route("/input")
def input_file():
    file_obj = text_processing.get_file_obj()
    count_obj = len(file_obj)

    return render_template(
        render_list[1],
        header_message=header_list[1],
        file_content=file_obj,
        character_count=count_obj,
    )


@main_bp.route("/lists")
@login_required
def lists():
    memo_table = get_memo_table()
    memo_categories = get_categories(memo_table)

    memo_count = get_count_memo_number()

    return render_template(
        render_list[2],
        header_message=header_list[2],
        memo_lists=memo_table,
        categories=memo_categories,
        memo_count=memo_count,
    )


@main_bp.route("/details")
@login_required
def lists_details():
    memo_table = db.session.scalars(
        db.select(Memo).filter_by(user_id=current_user.id).order_by(Memo.id.asc())
    ).all()

    return render_template(
        render_list[3],
        header_message=header_list[3],
        memo_lists=memo_table,
    )


@main_bp.route("/delete")
@login_required
def lists_delete():
    form = InputForm()

    memo_table = db.session.scalars(
        db.select(Memo).filter_by(user_id=current_user.id).order_by(Memo.id.asc())
    ).all()

    return render_template(
        render_list[4],
        header_message=header_list[4],
        form=form,
        memo_lists=memo_table,
    )
