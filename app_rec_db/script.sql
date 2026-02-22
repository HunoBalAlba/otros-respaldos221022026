-- Crear la base de datos
CREATE DATABASE password_recovery;

-- Conectar a la base de datos
\c password_recovery;

-- Crear tabla de usuarios
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    reset_token VARCHAR(6),
    token_expiry TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear tabla de historial de tokens
CREATE TABLE token_history (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    token VARCHAR(6) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    used_at TIMESTAMP,
    is_valid BOOLEAN DEFAULT TRUE
);

-- Insertar datos de prueba
INSERT INTO users (username, email, password) VALUES
('usuario1', 'usuario1@example.com', 'hash_password_1'),
('usuario2', 'usuario2@example.com', 'hash_password_2'),
('usuario3', 'usuario3@example.com', 'hash_password_3'),
('usuario4', 'usuario4@example.com', 'hash_password_4');