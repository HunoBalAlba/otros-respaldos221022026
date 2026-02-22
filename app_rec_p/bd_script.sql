-- Crear la base de datos
CREATE DATABASE db_recuperacion;

-- Conectar a la base de datos
\c db_recuperacion

-- Crear la tabla usuario
CREATE TABLE usuario (
    id SERIAL PRIMARY KEY,
    correo VARCHAR(255) UNIQUE NOT NULL,
    contrasena_hash VARCHAR(255) NOT NULL,
    token_recuperacion VARCHAR(6),
    token_expiracion TIMESTAMP,
    intentos_recuperacion INTEGER DEFAULT 0,
    ultimo_intento TIMESTAMP,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear índices
CREATE INDEX idx_correo ON usuario(correo);
CREATE INDEX idx_token ON usuario(token_recuperacion);