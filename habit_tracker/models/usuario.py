"""
models/usuario.py — Modelo de domínio: Usuário
"""


class Usuario:
    def __init__(self, nome: str, email: str, username: str,
                 senha_hash: str = None, role: str = "user", id: int = None):
        self.id          = id
        self.nome        = nome
        self.email       = email.lower().strip()
        self.username    = username.lower().strip()
        self.senha_hash  = senha_hash
        self.role        = role  # "user" ou "admin"

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"

    def to_dict(self) -> dict:
        return {
            "id":       self.id,
            "nome":     self.nome,
            "email":    self.email,
            "username": self.username,
            "role":     self.role,
        }

    @classmethod
    def from_row(cls, row: dict) -> "Usuario":
        return cls(
            id         = row["id"],
            nome       = row["nome"],
            email      = row["email"],
            username   = row["username"],
            senha_hash = row.get("senha_hash"),
            role       = row.get("role", "user"),
        )

    def __repr__(self):
        return f"<Usuario id={self.id} username='{self.username}' role='{self.role}'>"
