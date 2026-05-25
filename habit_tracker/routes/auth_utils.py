"""
routes/auth_utils.py — Utilitários de autenticação
"""

from functools import wraps
from flask import session, jsonify


def login_required(f):
    """Decorator: bloqueia rota se usuário não estiver logado."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if "usuario_id" not in session:
            return jsonify({"erro": "Autenticação necessária."}), 401
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    """Decorator: bloqueia rota se usuário não for admin."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if "usuario_id" not in session:
            return jsonify({"erro": "Autenticação necessária."}), 401
        if session.get("usuario_role") != "admin":
            return jsonify({"erro": "Acesso restrito a administradores."}), 403
        return f(*args, **kwargs)
    return decorated


def usuario_logado_id() -> int:
    return session.get("usuario_id")
