"""
routes/registro_routes.py — Controller: Registros
Inclui data, horário e filtro por usuário logado.
"""

from datetime import date
from flask import Blueprint, request, jsonify
from models.registro import Registro
from repositories.registro_repository import RegistroRepository
from repositories.habito_repository import HabitoRepository
from routes.auth_utils import login_required, admin_required, usuario_logado_id

registro_bp  = Blueprint("registros", __name__, url_prefix="/registros")
repo_reg     = RegistroRepository()
repo_hab     = HabitoRepository()


# ──────────────────────────────────────────────
# POST /registros — Criar registro
# ──────────────────────────────────────────────
@registro_bp.route("", methods=["POST"])
@login_required
def criar():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Payload JSON inválido."}), 400

    habito_id   = dados.get("habito_id")
    feito       = dados.get("feito", False)
    data_str    = dados.get("data") or date.today().isoformat()
    horario_str = dados.get("horario")  # "HH:MM" ou None
    uid         = usuario_logado_id()

    if not habito_id:
        return jsonify({"erro": "O campo habito_id é obrigatório."}), 422

    # Valida se o hábito pertence ao usuário
    habito = repo_hab.buscar_por_id(int(habito_id), uid)
    if not habito:
        return jsonify({"erro": f"Hábito {habito_id} não encontrado."}), 404

    if repo_reg.existe_hoje(int(habito_id), data_str, uid):
        return jsonify({
            "erro": (
                f"Já existe um registro para '{habito.nome}' em {data_str}. "
                "Use PATCH para alterar o status."
            )
        }), 409

    registro = Registro(
        habito_id  = int(habito_id),
        usuario_id = uid,
        data       = data_str,
        horario    = horario_str,
        feito      = bool(feito),
    )
    registro = repo_reg.salvar(registro)
    return jsonify({"mensagem": "Registro criado!", "registro": registro.to_dict()}), 201


# ──────────────────────────────────────────────
# GET /registros — Histórico do usuário
# ──────────────────────────────────────────────
@registro_bp.route("", methods=["GET"])
@login_required
def listar():
    registros = repo_reg.listar_por_usuario(usuario_logado_id())
    return jsonify([r.to_dict() for r in registros]), 200


# ──────────────────────────────────────────────
# GET /registros/historico — Apenas concluídos
# ──────────────────────────────────────────────
@registro_bp.route("/historico", methods=["GET"])
@login_required
def historico():
    registros = repo_reg.historico_concluidos(usuario_logado_id())
    return jsonify([r.to_dict() for r in registros]), 200


# ──────────────────────────────────────────────
# GET /registros/habito/<id> — Registros de um hábito
# ──────────────────────────────────────────────
@registro_bp.route("/habito/<int:habito_id>", methods=["GET"])
@login_required
def por_habito(habito_id: int):
    uid       = usuario_logado_id()
    registros = repo_reg.buscar_por_habito(habito_id, uid)
    return jsonify([r.to_dict() for r in registros]), 200


# ──────────────────────────────────────────────
# PATCH /registros/<id>/status — Atualizar status
# ──────────────────────────────────────────────
@registro_bp.route("/<int:registro_id>/status", methods=["PATCH"])
@login_required
def atualizar_status(registro_id: int):
    dados = request.get_json()
    if dados is None or "feito" not in dados:
        return jsonify({"erro": "Campo 'feito' é obrigatório."}), 422

    atualizado = repo_reg.atualizar_status(registro_id, bool(dados["feito"]), usuario_logado_id())
    if not atualizado:
        return jsonify({"erro": "Registro não encontrado."}), 404
    return jsonify({"mensagem": "Status atualizado."}), 200


# ──────────────────────────────────────────────
# GET /registros/admin/todos — Admin: todos os registros
# ──────────────────────────────────────────────
@registro_bp.route("/admin/todos", methods=["GET"])
@admin_required
def admin_listar_todos():
    registros = repo_reg.listar_todos()
    return jsonify([r.to_dict() for r in registros]), 200
