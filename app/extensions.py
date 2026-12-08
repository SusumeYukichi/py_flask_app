from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

# ======================================
# アンパック代入
migrate, csrf, db, login_manager = (
    Migrate(),
    CSRFProtect(),
    SQLAlchemy(),
    LoginManager(),
)
