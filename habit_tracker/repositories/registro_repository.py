"""
repositories/registro_repository.py — CRUD da tabela registros (habit_db)
Inclui horário de execução e filtro por usuario_id.
"""

from database.habit_connection import HabitConnection
from models.registro import Registro


class RegistroRepository:

    def salvar(self, registro: Registro) -> Registro:
        sql = """
            INSERT INTO registros (data, horario, feito, habito_id, usuario_id)
            VALUES (%s, %s, %s, %s, %s)
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (
                registro.data,
                registro.horario,
                int(registro.feito),
                registro.habito_id,
                registro.usuario_id,
            ))
            conn.commit()
            registro.id = cur.lastrowid
            return registro
        except Exception as e:
            err = str(e).lower()
            if "duplicate" in err or "unique" in err:
                raise ValueError(
                    f"Já existe um registro para o hábito {registro.habito_id} "
                    f"na data {registro.data}. Use PATCH para alterar o status."
                )
            raise
        finally:
            conn.close()

    def listar_por_usuario(self, usuario_id: int) -> list:
        """Histórico completo do usuário logado."""
        sql = """
            SELECT
                r.id, r.data, r.horario, r.feito, r.habito_id, r.usuario_id,
                h.nome AS habito_nome, h.categoria
            FROM registros r
            INNER JOIN habitos h ON h.id = r.habito_id
            WHERE r.usuario_id = %s
            ORDER BY r.data DESC, r.horario DESC, r.id DESC
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (usuario_id,))
            return [Registro.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def listar_todos(self) -> list:
        """Somente para admin — todos os registros."""
        sql = """
            SELECT
                r.id, r.data, r.horario, r.feito, r.habito_id, r.usuario_id,
                h.nome AS habito_nome, h.categoria
            FROM registros r
            INNER JOIN habitos h ON h.id = r.habito_id
            ORDER BY r.data DESC, r.id DESC
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql)
            return [Registro.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def buscar_por_habito(self, habito_id: int, usuario_id: int) -> list:
        sql = """
            SELECT r.id, r.data, r.horario, r.feito, r.habito_id, r.usuario_id,
                   h.nome AS habito_nome, h.categoria
            FROM registros r
            INNER JOIN habitos h ON h.id = r.habito_id
            WHERE r.habito_id = %s AND r.usuario_id = %s
            ORDER BY r.data DESC
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (habito_id, usuario_id))
            return [Registro.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def existe_hoje(self, habito_id: int, data: str, usuario_id: int) -> bool:
        sql = """
            SELECT COUNT(*) AS total FROM registros
            WHERE habito_id = %s AND data = %s AND usuario_id = %s
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (habito_id, data, usuario_id))
            return cur.fetchone()["total"] > 0
        finally:
            conn.close()

    def atualizar_status(self, registro_id: int, feito: bool, usuario_id: int) -> bool:
        """Só atualiza se o registro pertence ao usuário."""
        sql = "UPDATE registros SET feito = %s WHERE id = %s AND usuario_id = %s"
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (int(feito), registro_id, usuario_id))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def historico_concluidos(self, usuario_id: int) -> list:
        """Retorna apenas os registros marcados como concluídos."""
        sql = """
            SELECT
                r.id, r.data, r.horario, r.feito, r.habito_id, r.usuario_id,
                h.nome AS habito_nome, h.categoria
            FROM registros r
            INNER JOIN habitos h ON h.id = r.habito_id
            WHERE r.usuario_id = %s AND r.feito = 1
            ORDER BY r.data DESC, r.horario DESC
        """
        conn = HabitConnection.get()
        try:
            cur = HabitConnection.cursor(conn)
            cur.execute(sql, (usuario_id,))
            return [Registro.from_row(r) for r in cur.fetchall()]
        finally:
            conn.close()
