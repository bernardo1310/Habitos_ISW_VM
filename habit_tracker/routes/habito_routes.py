"""
routes/habito_routes.py — Controller: Hábitos
Todos os endpoints exigem login. Dados filtrados por usuário.
"""

from flask import Blueprint, request, jsonify, session
from models.habito import Habito
from repositories.habito_repository import HabitoRepository
from repositories.usuario_repository import UsuarioRepository
from routes.auth_utils import login_required, admin_required, usuario_logado_id

habito_bp = Blueprint("habitos", __name__, url_prefix="/habitos")
repo       = HabitoRepository()
repo_user  = UsuarioRepository()


# ──────────────────────────────────────────────
# POST /habitos — Cadastrar hábito
# ──────────────────────────────────────────────
@habito_bp.route("", methods=["POST"])
@login_required
def criar():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Payload JSON inválido."}), 400

    habito = Habito(
        nome       = dados.get("nome", ""),
        descricao  = dados.get("descricao", ""),
        categoria  = dados.get("categoria", "Geral"),
        usuario_id = usuario_logado_id(),
    )

    erros = habito.validar()
    if erros:
        return jsonify({"erros": erros}), 422

    habito = repo.salvar(habito)
    return jsonify({"mensagem": "Hábito criado!", "habito": habito.to_dict()}), 201


# ──────────────────────────────────────────────
# GET /habitos — Listar hábitos do usuário
# ──────────────────────────────────────────────
@habito_bp.route("", methods=["GET"])
@login_required
def listar():
    habitos = repo.listar_por_usuario(usuario_logado_id())
    return jsonify([h.to_dict() for h in habitos]), 200


# ──────────────────────────────────────────────
# GET /habitos/categorias — Categorias do usuário
# ──────────────────────────────────────────────
@habito_bp.route("/categorias", methods=["GET"])
@login_required
def categorias():
    cats = repo.listar_categorias(usuario_logado_id())
    return jsonify(cats), 200


# ──────────────────────────────────────────────
# GET /habitos/<id> — Buscar por ID
# ──────────────────────────────────────────────
@habito_bp.route("/<int:habito_id>", methods=["GET"])
@login_required
def buscar(habito_id: int):
    habito = repo.buscar_por_id(habito_id, usuario_logado_id())
    if not habito:
        return jsonify({"erro": "Hábito não encontrado."}), 404
    return jsonify(habito.to_dict()), 200


# ──────────────────────────────────────────────
# DELETE /habitos/<id> — Remover hábito
# ──────────────────────────────────────────────
@habito_bp.route("/<int:habito_id>", methods=["DELETE"])
@login_required
def deletar(habito_id: int):
    removido = repo.deletar(habito_id, usuario_logado_id())
    if not removido:
        return jsonify({"erro": "Hábito não encontrado."}), 404
    return jsonify({"mensagem": "Hábito removido."}), 200


# ──────────────────────────────────────────────
# GET /habitos/admin/todos — Admin: todos os hábitos
# ──────────────────────────────────────────────
@habito_bp.route("/admin/todos", methods=["GET"])
@admin_required
def admin_listar_todos():
    habitos = repo.listar_todos()
    return jsonify([h.to_dict() for h in habitos]), 200
