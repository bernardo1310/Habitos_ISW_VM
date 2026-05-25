"""
repositories/usuario_repository.py — CRUD da tabela usuarios (auth_db)
Gerencia cadastro, login e busca de usuários.
"""

import bcrypt
from database.auth_connection import AuthConnection
from models.usuario import Usuario


class UsuarioRepository:

    def criar(self, nome: str, email: str, username: str, senha: str, role: str = "user") -> Usuario:
        """Cadastra novo usuário com senha criptografada."""
        senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()
        sql = """
            INSERT INTO usuarios (nome, email, username, senha_hash, role)
            VALUES (%s, %s, %s, %s, %s)
        """
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute(sql, (nome, email.lower().strip(), username.lower().strip(), senha_hash, role))
            conn.commit()
            usuario = Usuario(nome=nome, email=email, username=username,
                              senha_hash=senha_hash, role=role, id=cur.lastrowid)
            return usuario
        finally:
            conn.close()

    def buscar_por_login(self, login: str) -> "Usuario | None":
        """Busca por username ou email."""
        sql = """
            SELECT id, nome, email, username, senha_hash, role
            FROM usuarios
            WHERE username = %s OR email = %s
            LIMIT 1
        """
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute(sql, (login.lower().strip(), login.lower().strip()))
            row = cur.fetchone()
            return Usuario.from_row(row) if row else None
        finally:
            conn.close()

    def buscar_por_id(self, usuario_id: int) -> "Usuario | None":
        sql = "SELECT id, nome, email, username, senha_hash, role FROM usuarios WHERE id = %s"
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute(sql, (usuario_id,))
            row = cur.fetchone()
            return Usuario.from_row(row) if row else None
        finally:
            conn.close()

    def listar_todos(self) -> list:
        """Apenas para admin."""
        sql = "SELECT id, nome, email, username, role FROM usuarios ORDER BY id"
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute(sql)
            return [Usuario.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def email_existe(self, email: str) -> bool:
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute("SELECT COUNT(*) AS total FROM usuarios WHERE email = %s", (email.lower(),))
            return cur.fetchone()["total"] > 0
        finally:
            conn.close()

    def username_existe(self, username: str) -> bool:
        conn = AuthConnection.get()
        try:
            cur = AuthConnection.cursor(conn)
            cur.execute("SELECT COUNT(*) AS total FROM usuarios WHERE username = %s", (username.lower(),))
            return cur.fetchone()["total"] > 0
        finally:
            conn.close()

    def verificar_senha(self, usuario: Usuario, senha: str) -> bool:
        """Compara senha digitada com o hash armazenado."""
        return bcrypt.checkpw(senha.encode(), usuario.senha_hash.encode())
