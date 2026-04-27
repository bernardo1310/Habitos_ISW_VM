from app.database.conexao import ConexaoBanco
from app.models.registro import Registro


class RepositorioRegistro:

    def criar(self, registro: Registro):
        conn = ConexaoBanco.obter_conexao()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM registros WHERE habito_id = %s AND data = %s",
            (registro.habito_id, registro.data)
        )

        if cursor.fetchone():
            cursor.close()
            conn.close()
            return False

        cursor.execute(
            "INSERT INTO registros (habito_id, data, status) VALUES (%s, %s, %s)",
            (registro.habito_id, registro.data, registro.status)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return True

    def listar_todos(self):
        conn = ConexaoBanco.obter_conexao()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, habito_id, data, status
            FROM registros
        """)

        rows = cursor.fetchall()

        registros = []
        for row in rows:
            registros.append(
                Registro(
                    id=row[0],
                    habito_id=row[1],
                    data=row[2],
                    status=row[3]
                )
            )

        cursor.close()
        conn.close()

        return registros