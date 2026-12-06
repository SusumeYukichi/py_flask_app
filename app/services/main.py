from flask_login import current_user

from ..extensions import db
from ..models import Memo


def get_memo_table():
    memo_table = db.select(Memo).filter_by(user_id=current_user.id)

    return memo_table


# ========================================
# 機能の集約
def get_memo_list():
    memo_table = get_memo_table()

    return memo_table
