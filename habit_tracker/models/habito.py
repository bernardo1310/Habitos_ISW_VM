"""
models/habito.py — Modelo de domínio: Hábito
Agora vinculado a um usuário e opcionalmente a uma categoria.
"""


class Habito:
    def __init__(self, nome: str, descricao: str, usuario_id: int,
                 categoria: str = None, id: int = None):
        self.id          = id
        self.nome        = nome
        self.descricao   = descricao
        self.usuario_id  = usuario_id
        self.categoria   = categoria or "Geral"

    def validar(self) -> list:
        erros = []
        if not self.nome or not self.nome.strip():
            erros.append("O nome do hábito é obrigatório.")
        if len(self.nome.strip()) > 100:
            erros.append("O nome deve ter no máximo 100 caracteres.")
        if not self.descricao or not self.descricao.strip():
            erros.append("A descrição do hábito é obrigatória.")
        return erros

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "nome":       self.nome,
            "descricao":  self.descricao,
            "categoria":  self.categoria,
            "usuario_id": self.usuario_id,
        }

    @classmethod
    def from_row(cls, row: dict) -> "Habito":
        return cls(
            id          = row["id"],
            nome        = row["nome"],
            descricao   = row["descricao"],
            usuario_id  = row["usuario_id"],
            categoria   = row.get("categoria", "Geral"),
        )

    def __repr__(self):
        return f"<Habito id={self.id} nome='{self.nome}' usuario_id={self.usuario_id}>"
