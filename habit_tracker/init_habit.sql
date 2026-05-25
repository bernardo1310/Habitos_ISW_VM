-- ─────────────────────────────────────────────────────────────
-- init_habit.sql — Banco de dados da aplicação (habit_db)
-- Criado automaticamente pelo container db_habit na primeira vez
-- ─────────────────────────────────────────────────────────────

CREATE DATABASE IF NOT EXISTS habit_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE habit_db;

-- Tabela de hábitos (vinculados ao usuario_id do auth_db)
CREATE TABLE IF NOT EXISTS habitos (
    id          INT          AUTO_INCREMENT PRIMARY KEY,
    nome        VARCHAR(100) NOT NULL,
    descricao   TEXT         NOT NULL,
    categoria   VARCHAR(100) NOT NULL DEFAULT 'Geral',
    usuario_id  INT          NOT NULL,
    criado_em   DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Tabela de registros de execução
CREATE TABLE IF NOT EXISTS registros (
    id          INT     AUTO_INCREMENT PRIMARY KEY,
    data        DATE    NOT NULL,
    horario     TIME    DEFAULT NULL,
    feito       TINYINT NOT NULL DEFAULT 0,
    habito_id   INT     NOT NULL,
    usuario_id  INT     NOT NULL,
    criado_em   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_habito
        FOREIGN KEY (habito_id) REFERENCES habitos(id)
        ON DELETE CASCADE,
    CONSTRAINT uq_habito_data_usuario
        UNIQUE (habito_id, data, usuario_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
