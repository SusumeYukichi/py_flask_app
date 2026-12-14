import re
from pathlib import Path

from flask import current_app

# ======================================


def get_root_dir():
    root_dir = Path(current_app.root_path)

    return root_dir


def get_save_dir(root_dir):
    save_dir = root_dir / "instance" / "text_files"
    save_path = save_dir / "output.txt"

    return save_dir, save_path


def get_file_path(root_dir):
    file_path = root_dir / "text_files" / "input" / "input.txt"
    current_app.logger.info("input.txtのパス取得が完了しました.")

    return file_path


def read_file(file_path):
    read_obj = file_path.read_text(encoding="utf-8")

    # 入力ファイルの空行削除
    if read_obj.endswith("\n"):
        read_obj = read_obj.rstrip("\n")

    current_app.logger.info("input.txtの読み込みが完了しました.")
    return read_obj


def get_list_obj(file_obj):
    list_obj = file_obj.split("\n")

    return list_obj


def get_new_list(list_obj):
    new_list = []
    for i, obj in enumerate(list_obj):
        replace_obj = (
            obj.replace("。", ".\n")
            .replace("：", ":\n")
            .replace("、", ",")
            .replace("（", " (")
            .replace("）", ") ")
        )

        new_list.append(f"{i + 1}. {replace_obj}")

    return new_list


def get_match_obj(file_obj):

    pattern_obj = re.compile(
        r"""
        [A-Za-z-]+ # -を含む1文字以上の英文字
        """,
        re.VERBOSE,
    )

    # match_obj　list型
    match_obj = pattern_obj.findall(file_obj)

    return match_obj


# ========================================
# 機能の集約
def get_file_obj():
    root_dir = get_root_dir()
    file_path = get_file_path(root_dir)
    file_obj = read_file(file_path)

    return file_obj


# 機能の集約
def get_replace_obj():
    file_obj = get_file_obj()
    list_obj = get_list_obj(file_obj)
    new_list = get_new_list(list_obj)
    replace_obj = "\n".join(new_list)
    return replace_obj


# 機能の集約
def get_regex_obj():
    file_obj = get_file_obj()
    regex_obj = get_match_obj(file_obj)

    return regex_obj


# ========================================
# データ整形結果
def get_save_obj():
    save_obj = get_replace_obj()

    return save_obj


# 保存処理
def write_file(save_obj):
    root_dir = get_root_dir()
    save_dir, save_path = get_save_dir(root_dir)
    save_dir.mkdir(parents=True, exist_ok=True)
    save_path.write_text(save_obj, encoding="utf-8")

    current_app.logger.info("ファイル保存が完了しました.")
