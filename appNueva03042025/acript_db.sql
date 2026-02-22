

select * from usuario_oauth;

select * from tokens_recuperacion;

select * from persona;

select * from usuario;

select * from recuperar_crear_cuenta;



delete from usuario where persona_id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 

delete from persona where id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 











select * from usuario_oauth;

select * from tokens_recuperacion;

select * from persona;

select * from usuario;




drop table IF EXISTS recuperar_crear_cuenta;

drop table IF EXISTS usuario_oauth;

drop table IF EXISTS tokens_recuperacion;

drop table IF EXISTS usuario;

drop table IF EXISTS persona;














-- Database: db_auth_recuperar_c

-- DROP DATABASE IF EXISTS db_auth_recuperar_c;

CREATE DATABASE db_auth_recuperar_c
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'es_BO.UTF-8'
    LC_CTYPE = 'es_BO.UTF-8'
    LOCALE_PROVIDER = 'libc'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;


-- Crear extensión para UUID si no existe
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";


CREATE TABLE persona (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    ci TEXT NOT NULL,
    nombres TEXT NOT NULL,
    paterno TEXT,
    materno TEXT,
    genero TEXT NOT NULL
);



CREATE TABLE usuario (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    tipo_usuario TEXT NOT NULL,
    persona_id UUID NOT NULL,

    correo TEXT NOT NULL UNIQUE,
    contrasena TEXT NOT NULL,
	esta_activo BOOLEAN DEFAULT FALSE,
    administrador_id UUID,
    CONSTRAINT fk_persona 
        FOREIGN KEY (persona_id) 
        REFERENCES persona(id)
        ON DELETE CASCADE
	
);
CREATE TABLE usuario_oauth (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	usuario_id UUID NOT NULL,
    nombre_completo TEXT NOT NULL,
    auth_google_id TEXT NOT NULL ,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

	CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuario(id)
        ON DELETE CASCADE
);

CREATE TABLE tokens_recuperacion (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    token TEXT NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_expiracion TIMESTAMP NOT NULL,
    usado BOOLEAN DEFAULT FALSE
    
);


----------------------------------------------------------
CREATE TABLE recuperar_crear_cuenta (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    usuario_id UUID NOT NULL,
   	token_recuperacion_id UUID NOT NULL,
    CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuario(id)
        ON DELETE CASCADE,
	CONSTRAINT fk_token_recuperacion
        FOREIGN KEY (token_recuperacion_id)
        REFERENCES tokens_recuperacion(id)
        ON DELETE CASCADE
);
---------------------------------------------------------------

