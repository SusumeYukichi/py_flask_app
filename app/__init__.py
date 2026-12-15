from pathlib import Path

from flask import Flask, render_template

from .admin import load_user
from .blueprints.auth import auth_bp
from .blueprints.main import main_bp
from .blueprints.memo import memo_bp
from .blueprints.text_processing import txt_bp
from .config import Config
from .extensions import csrf, db, login_manager, migrate


# ======================================
# 関数集約
def create_app(config_class=Config, flash_message="認証失敗"):
    # 本モジュールの1階層上の絶対パス
    APP_DIR = Path(__file__).resolve().parent

    # appインスタンス生成
    app = Flask(__name__, instance_path=str(APP_DIR / "instance"))

    app.config.from_object(config_class)

    # ======================================
    # 初期化
    # ======================================
    db.init_app(app)
    migrate.init_app(app, db, directory=str(APP_DIR / "migrations"))

    # csrf 初期化
    csrf.init_app(app)
    # ======================================
    # blueprint登録
    # ======================================

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(memo_bp)
    app.register_blueprint(txt_bp)

    # ======================================
    # login_manager
    # ======================================

    login_manager.init_app(app)
    login_manager.login_view = "auth.get_login"
    login_manager.login_message = f"{flash_message} 再ログインが必要です."
    login_manager.user_loader(load_user)

    # ======================================
    # エラーハンドラー
    # ======================================
    @app.errorhandler(404)
    def show_404_page(error, user_message="エラー内容"):
        print(f"{user_message}:\n{error.description}")

        return render_template(
            "error/404.html",
            header_message="ステータスコード:404",
            error_message=[
                "エラーメッセージ",
                "お探しのページは見つかりませんでした.",
            ],
        ), 404

    return app
