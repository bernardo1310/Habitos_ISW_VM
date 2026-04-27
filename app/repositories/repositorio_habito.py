from app.database.conexao import ConexaoBanco
from app.models.habito import Habito


class RepositorioHabito:

    def criar(self, habito: Habito):
        conn = ConexaoBanco.obter_conexao()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO habitos (nome) VALUES (%s)",
            (habito.nome,)
        )

        conn.commit()
        cursor.close()
        conn.close()

    def listar_todos(self):
        conn = ConexaoBanco.obter_conexao()
        cursor = conn.cursor()

        cursor.execute("SELECT id, nome FROM habitos")
        rows = cursor.fetchall()

        habitos = []
        for row in rows:
            habitos.append(Habito(id=row[0], nome=row[1]))

        cursor.close()
        conn.close()

        return habitos