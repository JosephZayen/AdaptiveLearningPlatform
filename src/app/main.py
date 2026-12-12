from flask import Flask, render_template, url_for, redirect
from app.blueprints.auth import create_auth_bp
from app.blueprints.calendar import create_calendar_bp
from app.blueprints.chat import create_chat_bp
from app.services.ai_interface import ai_interface
from app.services.chat_services import chat_manager
from config.project_path import STATIC_FOLDER, TEMPLATES_FOLDER
#from os import urandom


def create_app():
    app = Flask(__name__, static_folder=STATIC_FOLDER, template_folder=TEMPLATES_FOLDER)

    '''secret_key = urandom(32).hex()
    print(secret_key)'''

    app.secret_key = "7dd465dd467d7f4a6728e966ed2d2b5454f4f17369ed75c48195074273e9ec9e"
    app.register_blueprint(create_auth_bp())
    app.register_blueprint(create_calendar_bp())
    app.register_blueprint(create_chat_bp(chat_manager=chat_manager, ai_interface=ai_interface))


    @app.route("/", methods=["GET"])
    def index():
        return redirect(url_for("auth_bp.login"))

    @app.route("/home", methods=["GET"])
    def home():
        return render_template("main/base.html")

    return app

if(__name__ == "__main__"):
    app = create_app()
    app.run(debug=False)
