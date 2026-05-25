-- ─────────────────────────────────────────────────────────────
-- init_auth.sql — Banco de autenticação (auth_db)
-- Criado automaticamente pelo container db_auth na primeira vez
-- ─────────────────────────────────────────────────────────────

CREATE DATABASE IF NOT EXISTS auth_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE auth_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id          INT          AUTO_INCREMENT PRIMARY KEY,
    nome        VARCHAR(100) NOT NULL,
    email       VARCHAR(150) NOT NULL UNIQUE,
    username    VARCHAR(50)  NOT NULL UNIQUE,
    senha_hash  VARCHAR(255) NOT NULL,
    role        ENUM('user', 'admin') NOT NULL DEFAULT 'user',
    criado_em   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Usuário admin padrão (senha: admin123)
-- O hash abaixo é bcrypt de "admin123"
INSERT IGNORE INTO usuarios (nome, email, username, senha_hash, role)
VALUES (
    'Administrador',
    'admin@habittracker.com',
    'admin',
    '$2b$12$OFCBQ1Ap8bWjA0uQasbvXOqV7yQJpkuFDhUwhPY.Uh5kj57lDRC.m',
    'admin'
);
