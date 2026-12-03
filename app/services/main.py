from flask_login import current_user

from ..extensions import db
from ..models import Memo


def get_memo_table():
    db_obj = db.select(Memo).filter_by(user_id=current_user.id)
    memo_table = db.session.scalars(db_obj.order_by(Memo.id.asc())).all()

    return memo_table


def get_categories(memo_table):
    memo_categories = {memo.category for memo in memo_table}

    return memo_categories


def get_count_memo_number():
    db_obj = db.select(db.func.count(Memo.id)).where(Memo.user_id == current_user.id)
    memo_count = db.session.scalar(db_obj)

    return memo_count


# ========================================
# 機能の集約
def get_memo_list():
    memo_table = get_memo_table()
    memo_categories = get_categories(memo_table)
    memo_count = get_count_memo_number()

    return memo_table, memo_categories, memo_count
