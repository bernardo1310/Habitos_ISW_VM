"""
repositories/habito_repository.py — CRUD da tabela habitos (habit_db)
Todos os dados são filtrados por usuario_id.
"""

from database.habit_connection import HabitConnection
from models.habito import Habito


class HabitoRepository:

    def salvar(self, habito: Habito) -> Habito:
        sql = """
            INSERT INTO habitos (nome, descricao, categoria, usuario_id)
            VALUES (%s, %s, %s, %s)
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (habito.nome.strip(), habito.descricao.strip(),
                              habito.categoria, habito.usuario_id))
            conn.commit()
            habito.id = cur.lastrowid
            return habito
        finally:
            conn.close()

    def listar_por_usuario(self, usuario_id: int) -> list:
        """Retorna apenas os hábitos do usuário logado."""
        sql = """
            SELECT id, nome, descricao, categoria, usuario_id
            FROM habitos
            WHERE usuario_id = %s
            ORDER BY id DESC
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (usuario_id,))
            return [Habito.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def listar_todos(self) -> list:
        """Somente para admin — retorna hábitos de todos os usuários."""
        sql = "SELECT id, nome, descricao, categoria, usuario_id FROM habitos ORDER BY usuario_id, id"
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql)
            return [Habito.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def buscar_por_id(self, habito_id: int, usuario_id: int = None):
        """
        Busca hábito por ID.
        Se usuario_id informado, garante que pertence ao usuário (segurança).
        """
        if usuario_id:
            sql = "SELECT id, nome, descricao, categoria, usuario_id FROM habitos WHERE id = %s AND usuario_id = %s"
            params = (habito_id, usuario_id)
        else:
            sql = "SELECT id, nome, descricao, categoria, usuario_id FROM habitos WHERE id = %s"
            params = (habito_id,)
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, params)
            row = cur.fetchone()
            return Habito.from_row(row) if row else None
        finally:
            conn.close()

    def deletar(self, habito_id: int, usuario_id: int) -> bool:
        """Só deleta se o hábito pertence ao usuário."""
        sql = "DELETE FROM habitos WHERE id = %s AND usuario_id = %s"
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (habito_id, usuario_id))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def listar_categorias(self, usuario_id: int) -> list:
        """Retorna categorias distintas do usuário."""
        sql = """
            SELECT DISTINCT categoria FROM habitos
            WHERE usuario_id = %s
            ORDER BY categoria
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (usuario_id,))
            return [r["categoria"] for r in cur.fetchall()]
        finally:
            conn.close()
