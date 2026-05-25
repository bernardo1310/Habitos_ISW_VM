"""
database/habit_connection.py — Conexão com o banco de hábitos (habit_db)
"""

import mysql.connector
from config import HabitDatabaseConfig


class HabitConnection:
    @staticmethod
    def get():
        return mysql.connector.connect(
            host=HabitDatabaseConfig.HOST,
            port=HabitDatabaseConfig.PORT,
            user=HabitDatabaseConfig.USER,
            password=HabitDatabaseConfig.PASSWORD,
            database=HabitDatabaseConfig.DATABASE,
        )

    @staticmethod
    def cursor(conn):
        return conn.cursor(dictionary=True)
