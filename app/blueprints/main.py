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


# ======================================


@main_bp.route("/")
def index(header_message="トップページ画面", user_message="<認証機能>"):

    return render_template(
        "main/index.html",
        header_message=header_message,
        message_list=[
            user_message,
            "1.新規作成",
            "2.ログイン",
            "アプリケーションを開始する場合は認証してください.",
        ],
    )


# ======================================


@main_bp.route("/main")
@login_required
def main_page(header_message="用語管理画面", user_message="<用語管理>"):

    return render_template(
        "memo/main.html",
        header_message=header_message,
        message_list=[
            user_message,
            "1.用語作成:IT用語の登録",
            "2.内容確認:登録内容の詳細確認",
            "3.input.txt:テキストファイルの取得",
            "アプリケーションを終了する場合は，終了を押してください.",
        ],
    )


# ======================================


@main_bp.route("/lists")
@login_required
def lists_page(header_message="用語確認画面", user_message="<用語一覧>"):

    memos = Memo.query.all()

    return render_template(
        "memo/lists.html",
        header_message=header_message,
        message_list=[
            user_message,
            "詳細を確認する場合は一覧の数字をクリックしてください.",
        ],
        memo_lists=memos,
    )


# ======================================


@main_bp.route("/details/<int:memo_id>")
@login_required
def lists_details(memo_id, header_message="用語詳細画面"):

    memos = Memo.query.all()

    return render_template(
        "memo/details.html",
        header_message=header_message,
        user_message="<用語の詳細>",
        memo_lists=memos,
    )


# ======================================


@main_bp.route("/delete")
@login_required
def lists_delete(header_message="用語削除画面"):
    form = InputForm()

    memos = Memo.query.all()

    return render_template(
        "memo/delete.html",
        header_message=header_message,
        form=form,
        memo_lists=memos,
    )


# ========================================
@main_bp.route("/input")
def input_file(header_message="ファイル表示画面", user_message="<ファイル取得結果>"):
    file_obj = text_processing.get_file_obj()
    count_obj = len(file_obj)

    return render_template(
        "text_processing/input.html",
        header_message=header_message,
        user_message=user_message,
        message_list=[
            "<データ整形機能>",
            "改行表示:行番号追加と記号調整",
            "用語抽出:IT用語抽出",
            "確認する場合はボタンを押してください.",
        ],
        obj=file_obj,
        count_obj=count_obj,
    )
