from flask import Blueprint, render_template

from ..services import text_processing

txt_bp = Blueprint(
    "txt",
    __name__,
    url_prefix="/txt",
)


@txt_bp.route("/replace")
def new_line():
    header_message = "改行表示画面"

    replace_obj = text_processing.get_replace()

    return render_template(
        "text_processing/replace.html",
        header_message=header_message,
        replaced_result=replace_obj,
    )


@txt_bp.route("/regex")
def get_regex():
    header_message = "用語抽出画面"

    save_obj, save_path, set_count_obj = text_processing.get_regex()
    text_processing.write_file(save_obj, save_path)

    return render_template(
        "text_processing/regex.html",
        header_message=header_message,
        regex_list=save_obj,
        word_count=set_count_obj,
    )
