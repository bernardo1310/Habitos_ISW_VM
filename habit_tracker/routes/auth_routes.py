"""
routes/auth_routes.py — Cadastro, login e logout de usuários.
"""

from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
from repositories.usuario_repository import UsuarioRepository

auth_bp = Blueprint("auth", __name__)
repo    = UsuarioRepository()


# ──────────────────────────────────────────────
# GET / — Redireciona para login ou app
# ──────────────────────────────────────────────
@auth_bp.route("/")
def root():
    if "usuario_id" in session:
        return redirect(url_for("auth.app_index"))
    return redirect(url_for("auth.login_page"))


# ──────────────────────────────────────────────
# Página de login
# ──────────────────────────────────────────────
@auth_bp.route("/login")
def login_page():
    if "usuario_id" in session:
        return redirect(url_for("auth.app_index"))
    return render_template("login.html")


# ──────────────────────────────────────────────
# Página de cadastro
# ──────────────────────────────────────────────
@auth_bp.route("/cadastro")
def cadastro_page():
    if "usuario_id" in session:
        return redirect(url_for("auth.app_index"))
    return render_template("cadastro.html")


# ──────────────────────────────────────────────
# Página principal (protegida)
# ──────────────────────────────────────────────
@auth_bp.route("/app")
def app_index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login_page"))
    return render_template("index.html",
                           usuario_nome=session.get("usuario_nome"),
                           usuario_role=session.get("usuario_role"))


# ──────────────────────────────────────────────
# POST /auth/cadastro — Criar conta
# ──────────────────────────────────────────────
@auth_bp.route("/auth/cadastro", methods=["POST"])
def cadastrar():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Payload inválido."}), 400

    nome     = (dados.get("nome") or "").strip()
    email    = (dados.get("email") or "").strip()
    username = (dados.get("username") or "").strip()
    senha    = dados.get("senha") or ""

    erros = []
    if not nome:            erros.append("Nome é obrigatório.")
    if not email:           erros.append("E-mail é obrigatório.")
    if not username:        erros.append("Username é obrigatório.")
    if len(senha) < 6:      erros.append("Senha deve ter ao menos 6 caracteres.")
    if erros:
        return jsonify({"erros": erros}), 422

    if repo.email_existe(email):
        return jsonify({"erro": "E-mail já cadastrado."}), 409
    if repo.username_existe(username):
        return jsonify({"erro": "Username já em uso."}), 409

    usuario = repo.criar(nome=nome, email=email, username=username, senha=senha)
    return jsonify({"mensagem": "Conta criada com sucesso!", "usuario": usuario.to_dict()}), 201


# ──────────────────────────────────────────────
# POST /auth/login — Autenticar usuário
# ──────────────────────────────────────────────
@auth_bp.route("/auth/login", methods=["POST"])
def login():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Payload inválido."}), 400

    login_input = (dados.get("login") or "").strip()
    senha       = dados.get("senha") or ""

    if not login_input or not senha:
        return jsonify({"erro": "Login e senha são obrigatórios."}), 422

    usuario = repo.buscar_por_login(login_input)
    if not usuario or not repo.verificar_senha(usuario, senha):
        return jsonify({"erro": "Usuário ou senha inválidos."}), 401

    # Salva sessão
    session["usuario_id"]   = usuario.id
    session["usuario_nome"] = usuario.nome
    session["usuario_role"] = usuario.role

    return jsonify({
        "mensagem": f"Bem-vindo, {usuario.nome}!",
        "usuario":  usuario.to_dict()
    }), 200


# ──────────────────────────────────────────────
# POST /auth/logout — Encerrar sessão
# ──────────────────────────────────────────────
@auth_bp.route("/auth/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"mensagem": "Sessão encerrada."}), 200


# ──────────────────────────────────────────────
# GET /auth/me — Retorna usuário da sessão
# ──────────────────────────────────────────────
@auth_bp.route("/auth/me", methods=["GET"])
def me():
    if "usuario_id" not in session:
        return jsonify({"erro": "Não autenticado."}), 401
    return jsonify({
        "id":    session["usuario_id"],
        "nome":  session["usuario_nome"],
        "role":  session["usuario_role"],
    }), 200
