from flask import Blueprint, render_template
from flask_login import login_required

from ..forms import InputForm
from ..models import Memo
from ..services import text_processing

# ======================================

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
    "用語詳細画面",
]

render_list = [
    "main/index.html",
    "text_processing/input.html",
    "memo/main.html",
    "memo/lists.html",
    "memo/delete.html",
    "memo/details.html",
]

# ======================================


@main_bp.route("/")
def index():

    message_list = [
        "アプリケーションを開始する場合は認証してください.",
        "<認証機能一覧>",
        "1.ログイン:\nアカウント認証",
        "2.新規作成:\nアカウント登録",
    ]

    return render_template(
        render_list[0],
        message_list=message_list,
        header_message=header_list[0],
    )


# ======================================


@main_bp.route("/input")
def input_file():
    file_obj = text_processing.get_file_obj()
    count_obj = len(file_obj)

    message_list = [
        "<ファイル取得結果>",
    ]

    return render_template(
        render_list[1],
        header_message=header_list[1],
        message_list=message_list,
        obj=file_obj,
        count_obj=count_obj,
    )


# ======================================


@main_bp.route("/main")
@login_required
def main_page():

    message_list = [
        "<機能一覧>",
        "1.用語作成:\nIT用語の登録",
        "2.内容確認:\n登録内容の詳細確認",
        "3.input.txt:\nテキストファイルの取得",
        "アプリケーションを終了する場合は，終了を押してください.",
    ]

    return render_template(
        render_list[2],
        header_message=header_list[2],
        message_list=message_list,
    )


# ======================================


@main_bp.route("/lists")
@login_required
def lists_page():

    message_list = [
        "<登録用語一覧>",
        "詳細を確認する場合は一覧の数字をクリックしてください.",
    ]

    memos = Memo.query.all()

    return render_template(
        render_list[3],
        header_message=header_list[3],
        message_list=message_list,
        memo_lists=memos,
    )


# ======================================


@main_bp.route("/delete")
@login_required
def lists_delete():
    form = InputForm()

    memos = Memo.query.all()

    return render_template(
        render_list[4],
        header_message=header_list[4],
        form=form,
        memo_lists=memos,
    )


# ========================================
# 用語詳細ページ
@main_bp.route("/details/<int:memo_id>")
@login_required
def lists_details(memo_id):

    memos = Memo.query.all()

    message_list = [
        "<登録詳細ページ>",
    ]

    return render_template(
        render_list[-1],
        header_message=header_list[-1],
        message_list=message_list,
        memo_lists=memos,
    )
