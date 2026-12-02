import re
from pathlib import Path

from flask import current_app

# ======================================

root_dir = Path(current_app.root_path)
save_dir = root_dir / "instance" / "text_files"

# ======================================


def get_path():
    file_path = root_dir / "text_files" / "input" / "input.txt"
    current_app.logger.info("input.txtのパス取得が完了しました.")

    return file_path


def read_file(file_path):
    read_obj = file_path.read_text(encoding="utf-8")
    current_app.logger.info("input.txtの読み込みが完了しました.")
    return read_obj


def get_list_obj(read_obj):
    list_obj = read_obj.split("\n")

    return list_obj


def get_replace_obj(list_obj):
    new_list = []
    for obj in list_obj:
        lines = obj.replace("、", "\n").replace("。", "\n").replace("：", "\n")
        new_list.append(lines)
    save_obj = "\n".join(new_list)

    return save_obj


# ========================================
# 機能の集約
def get_replace():
    file_path = get_path()
    read_obj = read_file(file_path)
    list_obj = get_list_obj(read_obj)
    replace_obj = get_replace_obj(list_obj)
    return replace_obj


# ========================================
def get_match_obj(read_obj):

    pattern_obj = re.compile(
        r"""
        [A-Za-z-]+ # -を含む1文字以上の英文字
        """,
        re.VERBOSE,
    )

    # match_obj　list型
    match_obj = pattern_obj.findall(read_obj)

    return match_obj


# ======================================
def get_regex_obj(match_obj):

    # listのstr型変換
    save_obj = "\n".join(match_obj)

    return save_obj


# ======================================
# 機能の集約
def get_regex():
    file_path = get_path()
    read_obj = read_file(file_path)
    match_obj = get_match_obj(read_obj)
    save_obj = get_regex_obj(match_obj)
    set_count_obj = len(set(match_obj))
    save_path = save_dir / "output.txt"

    return save_obj, save_path, set_count_obj


# ======================================
def write_file(save_obj, save_path):
    save_dir.mkdir(parents=True, exist_ok=True)
    save_path.write_text(save_obj, encoding="utf-8")
    current_app.logger.info("ファイル保存が完了しました.")
