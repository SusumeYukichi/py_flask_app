import re
from pathlib import Path

# 絶対パス py_flask_app/app
from flask import current_app


# ======================================
def read_file():
    root_dir = Path(current_app.root_path)
    file_path = root_dir / "text_files" / "input" / "input.txt"
    with open(file_path, encoding="utf-8") as fn:
        read_obj = fn.read()
        if read_obj.endswith("\n"):
            # 入力ファイルの空行削除
            read_obj = read_obj.rstrip("\n")

    current_app.logger.info("input.txtの読み込みが完了しました.")
    return read_obj


# ======================================
def get_new_list(read_obj):
    new_list = []
    list_obj = read_obj.split("\n")
    for i, obj in enumerate(list_obj):
        obj_01 = obj.replace("。", ".\n").replace("、", ",\n")
        result = obj_01.replace("：", ":").replace("（", " (").replace("）", ") ")
        new_list.append(f"<{i + 1}>\n{result}")

    save_obj = "\n".join(new_list)

    return save_obj


# ========================================
# 正規表現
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


# ========================================
# データ整形処理　機能の集約
def get_replace_obj():
    read_obj = read_file()
    replace_obj = get_new_list(read_obj)
    return replace_obj


# ========================================
# 保存処理
def write_file(replace_obj):
    root_dir = Path(current_app.root_path)
    save_dir = root_dir / "instance" / "text_files"
    save_dir.mkdir(parents=True, exist_ok=True)
    save_path = save_dir / "output.txt"
    with open(save_path, mode="w", encoding="utf-8") as fn:
        fn.write(replace_obj)

    current_app.logger.info("ファイル保存が完了しました.")


# ========================================
# 正規表現　機能の集約
def get_regex_obj():
    read_obj = read_file()
    regex_obj = get_match_obj(read_obj)

    return regex_obj
