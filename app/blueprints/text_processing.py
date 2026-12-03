from flask import Blueprint, render_template

from ..services import text_processing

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


@txt_bp.route("/replace")
def get_replace():

    replace_obj = text_processing.get_replace_obj()

    save_obj = text_processing.get_save_obj()
    text_processing.write_file(save_obj)

    return render_template(
        render_list[0],
        header_message=header_list[0],
        replace_obj=replace_obj,
    )


@txt_bp.route("/regex")
def get_regex():

    regex_obj = text_processing.get_regex_obj()
    set_count_obj = len(set(regex_obj))

    return render_template(
        render_list[1],
        header_message=header_list[1],
        regex_list=regex_obj,
        word_count=set_count_obj,
    )
