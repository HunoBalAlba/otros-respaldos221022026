

select * from usuario_oauth;

select * from tokens_recuperacion;

select * from persona;

select * from usuario;

select * from recuperar_crear_cuenta;

select * from rol;

select * from usuario_tiene_rol;



delete from usuario where persona_id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 

delete from persona where id='91e5bd8f-79bb-46e7-bce6-839bcf46da92' 



---http://127.0.0.1:5050/browser/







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
-----------------------------------------------------------------------------------------------------------------------
DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	nro_registro TEXT,
	usuario_id UUID NOT NULL,
    CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuario(id)
        ON DELETE CASCADE	
);

DROP TABLE IF EXISTS instructor;  
CREATE TABLE instructor ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	especialidad TEXT,
	enlace_cv TEXT,
	nro_contrato TEXT,	
	usuario_id UUID NOT NULL,
    CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuario(id)
        ON DELETE CASCADE	
	
);
DROP TABLE IF EXISTS administrador;  
CREATE TABLE administrador(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	turno_trabajo TEXT,
	usuario_id UUID NOT NULL,
    CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuario(id)
        ON DELETE CASCADE	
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



DROP TABLE IF EXISTS costo;  
CREATE TABLE costo ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	monto TEXT,
	moneda TEXT,
	descripcion TEXT
);
INSERT INTO costo(monto,moneda,descripcion)VALUES
('230','Bs.','Precio regular');

select * from laboratorio;

DROP TABLE IF EXISTS laboratorio;  
CREATE TABLE laboratorio ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	cupo text,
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
select * from institucion;

DROP TABLE IF EXISTS institucion; 
CREATE TABLE institucion(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	universidad TEXT,
	facultad TEXT,
	carrera TEXT,
	
	nombre_institucion TEXT,
	sigla_institucion TEXT,
	celular TEXT,

	correo TEXT,
	direccion TEXT,
	detalle TEXT
);  

INSERT INTO institucion(universidad,facultad,carrera,nombre_institucion,sigla_institucion,direccion,celular,detalle)VALUES
('Mayor de San Andrés','Ciencias Puras y Naturales','Informática','Laboratorio Superior de Informática','LASIN','Av. Villazon Nro 1995
Monoblock Central - Segundo Patio Edif. Carrera de Informática - Piso 5','nro celular','algun detalle');
------ tabla de estudiante instructor y admin

----- tabla curso ---

DROP TABLE IF EXISTS curso;  
CREATE TABLE curso ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	paralelo TEXT,
	fecha_inicio TEXT,
	fecha_conclucion TEXT,	
	horas_por_dia TEXT,
	modalidad  TEXT NOT NULL,
	descripcion TEXT,	
	esta_cerrado BOOLEAN DEFAULT FALSE,
	costo_id  UUID NOT NULL,
	paquete_id UUID NOT NULL,
	institucion_id UUID NOT NULL,
	instructor_id UUID NOT NULL,
	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	
	CONSTRAINT fk_costo  FOREIGN KEY  (costo_id) REFERENCES costo (id) ON DELETE CASCADE,
	CONSTRAINT fk_paquete  FOREIGN KEY  (paquete_id) REFERENCES paquete (id) ON DELETE CASCADE,
	CONSTRAINT fk_institucion  FOREIGN KEY  (institucion_id) REFERENCES institucion (id) ON DELETE CASCADE,
	CONSTRAINT fk_instructor  FOREIGN KEY  (instructor_id) REFERENCES instructor (id) ON DELETE CASCADE,
	
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE
);


DROP TABLE IF EXISTS curso_tiene_laboratorio_horario;  
CREATE TABLE curso_tiene_laboratorio_horario(
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	curso_id UUID NOT NULL,
	horario_id UUID NOT NULL,
	laboratorio_id UUID NOT NULL,
	CONSTRAINT fk_curso
        FOREIGN KEY (curso_id)
        REFERENCES curso(id)
        ON DELETE CASCADE,
	CONSTRAINT fk_horario
        FOREIGN KEY (horario_id)
        REFERENCES horario(id)
        ON DELETE CASCADE,
	CONSTRAINT fk_laboratorio
        FOREIGN KEY (laboratorio_id)
        REFERENCES laboratorio(id)
        ON DELETE CASCADE
);
-------------------------------------- 
select * from laboratorio;
select * from ubicacion_gps;
DROP TABLE IF EXISTS ubicacion_gps;
CREATE TABLE IF NOT EXISTS ubicacion_gps(
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    latitud text ,
    longitud text ,
	descripcion text,
	esta_usado BOOLEAN DEFAULT FALSE,
		---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_hora_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE
);
INSERT INTO ubicacion_gps(latitud,longitud,descripcion)VALUES
('-16.50495327397748','-68.1297426792907','LASIN'),
('-16.503809511882263', '-68.12939332156792','Carrera de Informática FCPN - UMSA');

DROP TABLE IF EXISTS laboratorio;

CREATE TABLE IF NOT EXISTS laboratorio(
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    cupo integer,
    nombre text ,
    direccion text ,
    ubicacion_gps_id uuid,
    
    CONSTRAINT fk_ubicacion_gps FOREIGN KEY (ubicacion_gps_id)
        REFERENCES public.ubicacion_gps (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE CASCADE
)


select * from costo;

DROP TABLE IF EXISTS costo;  
CREATE TABLE costo ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	monto integer,
	moneda TEXT,
	descripcion TEXT
);

-------------------------------


select * from archivo;

DROP TABLE IF EXISTS archivo;  
CREATE TABLE archivo ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	nombre TEXT,
	extension TEXT,
	tamano_bytes FLOAT,
	es_elegido BOOLEAN DEFAULT FALSE,
		---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_hora_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE

);
-----------------------------
select * from paquete;

DROP TABLE IF EXISTS paquete;  
CREATE TABLE paquete ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	titulo TEXT,
	nivel TEXT,
	descripcion TEXT,
			---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_hora_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE
);

select * from paquete_tiene_archivo;

DROP TABLE IF EXISTS paquete_tiene_archivo;  

CREATE TABLE paquete_tiene_archivo ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	
	archivo_id UUID NOT NULL,
	paquete_id UUID NOT NULL,
	CONSTRAINT fk_archivo  FOREIGN KEY  (archivo_id) REFERENCES archivo (id) ON DELETE CASCADE,
	CONSTRAINT fk_paquete  FOREIGN KEY  (paquete_id) REFERENCES paquete (id) ON DELETE CASCADE,
	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	tipo_uso_archivo TEXT,
	
	esta_eliminado BOOLEAN DEFAULT FALSE,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE
);

------------------------------------------------
------------------------
select * from curso_publicado;

DROP TABLE IF EXISTS curso_publicado;  

CREATE TABLE curso_publicado ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	paralelo TEXT,
	
	fecha_inicio DATE DEFAULT CURRENT_DATE,
	fecha_conclucion DATE DEFAULT CURRENT_DATE,	
	
	horas_por_dia TEXT,
	modalidad  TEXT NOT NULL,
	descripcion TEXT,	
	esta_cerrado BOOLEAN DEFAULT FALSE,
	
	costo_id  UUID NOT NULL,
	paquete_id UUID NOT NULL,
	institucion_id UUID NOT NULL,
	instructor_id UUID NOT NULL,
	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE,
	fecha_hora_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	esta_modificado BOOLEAN DEFAULT FALSE,
	registrador_id UUID ,
	registro_id UUID ,
	
	CONSTRAINT fk_costo  FOREIGN KEY  (costo_id) REFERENCES costo (id) ON DELETE CASCADE,
	CONSTRAINT fk_paquete  FOREIGN KEY  (paquete_id) REFERENCES paquete (id) ON DELETE CASCADE,
	CONSTRAINT fk_institucion  FOREIGN KEY  (institucion_id) REFERENCES institucion (id) ON DELETE CASCADE,
	CONSTRAINT fk_instructor  FOREIGN KEY  (instructor_id) REFERENCES instructor (id) ON DELETE CASCADE,
	
	CONSTRAINT fk_registrador FOREIGN KEY (registrador_id) REFERENCES usuario(id) ON DELETE CASCADE
);
---------------------------------------------
select * from curso_publicado;

DROP TABLE IF EXISTS curso_publicado;  

CREATE TABLE curso_publicado ( 
	id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
	paralelo TEXT,
	duracion TEXT,
	
	fecha_inicio DATE DEFAULT CURRENT_DATE,
	fecha_conclucion DATE DEFAULT CURRENT_DATE,	
	
	horas_por_dia TEXT,
	modalidad  TEXT NOT NULL,
	descripcion TEXT,	
	esta_cerrado BOOLEAN DEFAULT FALSE,
	
		---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
	esta_eliminado BOOLEAN DEFAULT FALSE
);

select * from usuario;

select * from persona;

select * from estudiante;

------https://www.svgrepo.com/vectors/avatar/6
-----------http://127.0.0.1:5050/browser/