from flask import Blueprint, render_template

from ..services import text_processing

# ======================================

txt_bp = Blueprint(
    "txt",
    __name__,
    url_prefix="/txt",
)


# ======================================


@txt_bp.route("/replace")
def get_replace(header_message="改行表示画面", user_message="<改行結果>"):

    replace_obj = text_processing.get_replace_obj()
    count_obj = len(replace_obj)

    save_obj = text_processing.get_save_obj()
    text_processing.write_file(save_obj)

    return render_template(
        "text_processing/replace.html",
        header_message=header_message,
        user_message=user_message,
        obj=replace_obj,
        count_obj=count_obj,
    )


# ======================================


@txt_bp.route("/regex")
def get_regex(header_message="用語抽出画面", user_message="<抽出結果 (重複削除)>"):

    regex_obj = text_processing.get_regex_obj()
    set_count_obj = len(set(regex_obj))

    return render_template(
        "text_processing/regex.html",
        header_message=header_message,
        user_message=user_message,
        list_obj=regex_obj,
        count_obj=set_count_obj,
    )
