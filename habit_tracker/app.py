"""
app.py — Ponto de entrada da aplicação Flask
"""

from flask import Flask
from config import Config
from routes.auth_routes import auth_bp
from routes.habito_routes import habito_bp
from routes.registro_routes import registro_bp

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = Config.SECRET_KEY

# Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(habito_bp)
app.register_blueprint(registro_bp)


@app.errorhandler(404)
def not_found(e):
    return {"erro": "Recurso não encontrado."}, 404

@app.errorhandler(500)
def server_error(e):
    return {"erro": "Erro interno no servidor."}, 500


if __name__ == "__main__":
    print(f"[APP] Servidor rodando em http://{Config.HOST}:{Config.PORT}")
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
