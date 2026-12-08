from flask import Blueprint, render_template

from ..services import text_processing

# ======================================

txt_bp = Blueprint(
    "txt",
    __name__,
    url_prefix="/txt",
)

header_list = [
    "改行表示画面",
    "用語抽出画面",
]

render_list = [
    "text_processing/replace.html",
    "text_processing/regex.html",
]

# ======================================


@txt_bp.route("/replace")
def get_replace():

    message_list = [
        "<改行表示結果>",
    ]

    replace_obj = text_processing.get_replace_obj()

    save_obj = text_processing.get_save_obj()
    text_processing.write_file(save_obj)

    return render_template(
        render_list[0],
        message_list=message_list,
        header_message=header_list[0],
        obj=replace_obj,
    )


# ======================================


@txt_bp.route("/regex")
def get_regex():

    message_list = [
        "<用語抽出結果 (重複削除済)>",
    ]

    regex_obj = text_processing.get_regex_obj()
    set_count_obj = len(set(regex_obj))

    return render_template(
        render_list[1],
        message_list=message_list,
        header_message=header_list[1],
        list_obj=regex_obj,
        count_obj=set_count_obj,
    )
