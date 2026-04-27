from flask import Blueprint, request, redirect, render_template
from datetime import date

from app.repositories.repositorio_habito import RepositorioHabito
from app.repositories.repositorio_registro import RepositorioRegistro
from app.models.habito import Habito
from app.models.registro import Registro


bp = Blueprint("habitos", __name__)

repositorio_habito = RepositorioHabito()
repositorio_registro = RepositorioRegistro()


@bp.route("/")
def index():
    habitos = repositorio_habito.listar_todos()
    return render_template("index.html", habitos=habitos)


@bp.route("/adicionar-habito", methods=["POST"])
def adicionar_habito():
    nome = request.form.get("nome")

    if nome:
        habito = Habito(nome=nome)
        repositorio_habito.criar(habito)

    return redirect("/")


@bp.route("/adicionar-registro", methods=["POST"])
def adicionar_registro():
    habito_id = request.form.get("habito_id")

    if habito_id:
        registro = Registro(
            habito_id=int(habito_id),
            data=date.today(),
            status=True
        )

        repositorio_registro.criar(registro)

    return redirect("/")


@bp.route("/registros")
def listar_registros():
    registros = repositorio_registro.listar_todos()
    return render_template("registros.html", registros=registros)