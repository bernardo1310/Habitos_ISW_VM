"""
database/auth_connection.py — Conexão com o banco de autenticação (auth_db)
"""

import mysql.connector
from config import AuthDatabaseConfig


class AuthConnection:
    @staticmethod
    def get():
        return mysql.connector.connect(
            host=AuthDatabaseConfig.HOST,
            port=AuthDatabaseConfig.PORT,
            user=AuthDatabaseConfig.USER,
            password=AuthDatabaseConfig.PASSWORD,
            database=AuthDatabaseConfig.DATABASE,
        )

    @staticmethod
    def cursor(conn):
        return conn.cursor(dictionary=True)
