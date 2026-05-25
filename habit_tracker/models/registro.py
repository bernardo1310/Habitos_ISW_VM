"""
models/registro.py — Modelo de domínio: Registro
Agora inclui horário de execução e vínculo com usuário.
"""

from datetime import date, datetime


class Registro:
    def __init__(self, habito_id: int, usuario_id: int,
                 data: str = None, horario: str = None,
                 feito: bool = False, id: int = None,
                 habito_nome: str = None, categoria: str = None):
        self.id          = id
        self.habito_id   = habito_id
        self.usuario_id  = usuario_id
        self.data        = data or date.today().isoformat()
        self.horario     = horario  # "HH:MM" ou None
        self.feito       = feito
        self.habito_nome = habito_nome
        self.categoria   = categoria

    @property
    def feito_bool(self) -> bool:
        return bool(self.feito)

    @property
    def status_label(self) -> str:
        return "Concluído" if self.feito_bool else "Não realizado"

    def to_dict(self) -> dict:
        return {
            "id":          self.id,
            "habito_id":   self.habito_id,
            "usuario_id":  self.usuario_id,
            "habito_nome": self.habito_nome,
            "categoria":   self.categoria,
            "data":        str(self.data) if self.data else None,
            "horario":     str(self.horario)[:5] if self.horario else None,
            "feito":       self.feito_bool,
            "status_label": self.status_label,
        }

    @classmethod
    def from_row(cls, row: dict) -> "Registro":
        horario = row.get("horario")
        if horario and not isinstance(horario, str):
            # MySQL retorna timedelta para TIME
            total = int(horario.total_seconds())
            h, m  = divmod(total // 60, 60)
            horario = f"{h:02d}:{m:02d}"
        return cls(
            id          = row["id"],
            habito_id   = row["habito_id"],
            usuario_id  = row["usuario_id"],
            data        = str(row["data"]) if row.get("data") else None,
            horario     = horario,
            feito       = bool(row["feito"]),
            habito_nome = row.get("habito_nome"),
            categoria   = row.get("categoria"),
        )

    def __repr__(self):
        return f"<Registro id={self.id} habito_id={self.habito_id} data='{self.data}' horario='{self.horario}'>"
