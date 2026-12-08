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

message_list = [
    "認証",
    "エラー内容",
    "ステータスコード:404",
    "お探しのページは見つかりませんでした.",
]

render_list = [
    "error/404.html",
]

# ======================================


def create_app(config_class=Config):

    APP_DIR = Path(__file__).resolve().parent

    app = Flask(
        __name__,
        instance_path=str(APP_DIR / "instance"),
    )

    app.config.from_object(config_class)

    db.init_app(app)

    migrate.init_app(
        app,
        db,
        directory=str(APP_DIR / "migrations"),
    )

    csrf.init_app(app)
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(memo_bp)
    app.register_blueprint(txt_bp)

    login_manager.init_app(app)
    login_manager.login_view = "auth.get_login"
    login_manager.login_message = f"{message_list[0]} エラー 再ログインしてください."
    login_manager.user_loader(load_user)

    # エラーハンドラー
    @app.errorhandler(404)
    def show_404_page(error):
        print(f"{message_list[1]}\n{error.description}")

        return render_template(
            render_list[0],
            header_message=message_list[2],
            error_message=message_list[-1],
        ), 404

    return app
