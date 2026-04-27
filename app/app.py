from flask import Flask
from app.routes.rotas_habito import bp


def criar_app():
    app = Flask(__name__)
    app.register_blueprint(bp)
    return app


if __name__ == "__main__":
    app = criar_app()
    app.run(host="0.0.0.0", port=5000)