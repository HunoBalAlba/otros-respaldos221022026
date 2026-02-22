

select * from usuario_oauth;

select * from tokens_recuperacion;

select * from persona;

select * from usuario;

select * from recuperar_crear_cuenta;

select * from rol;

select * from usuario_tiene_rol;



delete from usuario where persona_id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 

delete from persona where id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 











select * from usuario_oauth;

select * from tokens_recuperacion;

select * from persona order by fecha_registro desc;

select * from usuario;




drop table IF EXISTS recuperar_crear_cuenta;

drop table IF EXISTS usuario_oauth;

drop table IF EXISTS tokens_recuperacion;

drop table IF EXISTS usuario;

drop table IF EXISTS persona;


drop table IF EXISTS rol;

drop table IF EXISTS usuario_tiene_rol;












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
    genero TEXT NOT NULL,
	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID 
);



CREATE TABLE usuario (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    foto_perfil BYTEA,
    persona_id UUID NOT NULL,

    correo TEXT NOT NULL UNIQUE,
    contrasena TEXT NOT NULL,
	
	esta_activo BOOLEAN DEFAULT FALSE,

    CONSTRAINT fk_persona 
        FOREIGN KEY (persona_id) 
        REFERENCES persona(id)
        ON DELETE CASCADE,
		---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	CONSTRAINT fk_usuario 
        FOREIGN KEY (registrador_id) 
        REFERENCES usuario(id)
        ON DELETE CASCADE
	
);

CREATE TABLE rol(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	tipo_usuario TEXT NOT NULL
);


CREATE TABLE usuario_tiene_rol (
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	usuario_id UUID NOT NULL,
	rol_id UUID NOT NULL,
	CONSTRAINT fk_usuario 
        FOREIGN KEY (usuario_id) 
        REFERENCES usuario(id)
        ON DELETE CASCADE,
	CONSTRAINT fk_rol 
        FOREIGN KEY (rol_id) 
        REFERENCES rol(id)
        ON DELETE CASCADE,
			---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	CONSTRAINT fk_usuario_registrador 
        FOREIGN KEY (registrador_id) 
        REFERENCES usuario(id)
        ON DELETE CASCADE
	
);
CREATE TABLE usuario_oauth (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	usuario_id UUID NOT NULL,
    nombre_completo TEXT NOT NULL,
    auth_google_id TEXT NOT NULL ,
	
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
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

INSERT INTO rol (tipo_usuario) VALUES 
('estudiante'),
('instructor'),
('administrador'),
('superadministrador');


---- empecemos con las tablas de:---
CREATE TABLE modalidad_duracion(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	modalidad TEXT NOT NULL,
	duracion TEXT NOT NULL
);
INSERT INTO modalidad_duracion(modalidad,duracion)VALUES
('presencial','dos semanas'),
('presencial','cuatro sabados'),
('virtual','dos semanas'),
('virtual','cuatro sabados');

DROP TABLE IF EXISTS costo;  
CREATE TABLE costo ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	monto TEXT,
	moneda TEXT,
	descripcion TEXT
);
INSERT INTO costo(monto,moneda,descripcion)VALUES
('230','Bs.','Precio regular');

DROP TABLE IF EXISTS paquete;  
CREATE TABLE paquete ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	titulo TEXT,
	nivel TEXT,
	nombre_archivo_contenido TEXT,
	nombre_archivo_video TEXT,
	nombre_archivo_gif TEXT,
	nombre_logo TEXT,
	descripcion TEXT
);

DROP TABLE IF EXISTS laboratorio;  
CREATE TABLE laboratorio ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	cupo TEXT,
	ubicacion_gps TEXT,
	nombre TEXT,
	direccion TEXT
);

INSERT INTO laboratorio(cupo,ubicacion_gps,nombre,direccion)VALUES
('0','','virtual','');

DROP TABLE IF EXISTS horario;  
CREATE TABLE horario ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	codigos_de_celda TEXT
);

CREATE TABLE laboratorio_horario(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	esta_ocupado BOOLEAN DEFAULT TRUE,
	horario_id UUID NOT NULL,
	laboratorio_id UUID NOT NULL,
	CONSTRAINT fk_horario
        FOREIGN KEY (horario_id)
        REFERENCES horario(id)
        ON DELETE CASCADE,
	CONSTRAINT fk_laboratorio
        FOREIGN KEY (laboratorio_id)
        REFERENCES laboratorio(id)
        ON DELETE CASCADE
);

CREATE TABLE institucion(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	nombre TEXT,
	direccion TEXT,
	detalle TEXT,
	ubicacion_gps TEXT
);