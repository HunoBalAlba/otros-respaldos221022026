-- Crear base de datos
CREATE DATABASE recuperacion_contrasena;

-- Conectar a base de datos
\c recuperacion_contrasena;

-- Crear tabla usuarios
CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre_usuario VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contrasena VARCHAR(255) NOT NULL
);

-- Crear tabla tokens_recuperacion
CREATE TABLE tokens_recuperacion (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER REFERENCES usuarios(id),
    token VARCHAR(6) NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_expiracion TIMESTAMP NOT NULL,
    usado BOOLEAN DEFAULT FALSE
);

-- Insertar usuarios de prueba
INSERT INTO usuarios (nombre_usuario, correo, contrasena) VALUES
('usuario1', 'usuario1@ejemplo.com', 'contrasena_hasheada1'),
('usuario2', 'usuario2@ejemplo.com', 'contrasena_hasheada2'),
('usuario3', 'usuario3@ejemplo.com', 'contrasena_hasheada3');