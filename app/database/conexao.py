import mysql.connector


class ConexaoBanco:

    @staticmethod
    def obter_conexao():
        return mysql.connector.connect(
            host="localhost",
            user="bernardo",
            password="@Befre1310",
            database="habitos_db"
        )