"""
config.py — Configurações da aplicação
Dois bancos: auth_db (usuários) e habit_db (hábitos/registros)
"""

import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "habitos-secret-2025")
    DEBUG      = os.environ.get("DEBUG", "true").lower() == "true"
    HOST       = os.environ.get("HOST", "0.0.0.0")
    PORT       = int(os.environ.get("PORT", 5000))


class AuthDatabaseConfig:
    """Banco de autenticação — usuários, senhas, roles."""
    HOST     = os.environ.get("AUTH_DB_HOST",     "localhost")
    PORT     = int(os.environ.get("AUTH_DB_PORT", 3306))
    USER     = os.environ.get("AUTH_DB_USER",     "root")
    PASSWORD = os.environ.get("AUTH_DB_PASSWORD", "senha")
    DATABASE = os.environ.get("AUTH_DB_DATABASE", "auth_db")


class HabitDatabaseConfig:
    """Banco de dados da aplicação — hábitos, categorias, registros."""
    HOST     = os.environ.get("HABIT_DB_HOST",     "localhost")
    PORT     = int(os.environ.get("HABIT_DB_PORT", 3306))
    USER     = os.environ.get("HABIT_DB_USER",     "root")
    PASSWORD = os.environ.get("HABIT_DB_PASSWORD", "senha")
    DATABASE = os.environ.get("HABIT_DB_DATABASE", "habit_db")
