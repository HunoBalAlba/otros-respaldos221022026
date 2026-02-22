select * from pago;

select * from inscripcion;

select * from persona;

select * from usuario;

select * from registro;

select * from instructor;

select * from estudiante;

select * from horario;

select * from curso;

select * from laboratorio;

select * from paquete;


delete from  curso where id='1'



---####################################################

select * from laboratorio;

DROP TABLE IF EXISTS laboratorio;  
CREATE TABLE laboratorio 
( 
	id SERIAL PRIMARY KEY,
	cupo TEXT,
	ubicacion_gps TEXT,
	nombre TEXT,
	direccion TEXT
	
);

INSERT INTO registro(id,administrador_id, usuario_id,fecha_r)
VALUES (0,0,0, NOW());

select * from horario;

DROP TABLE IF EXISTS horario;  
CREATE TABLE horario 
( 
	id SERIAL PRIMARY KEY,
	hora_inicio TEXT,
	hora_final TEXT,
	dias TEXT
);

INSERT INTO registro(id,administrador_id, usuario_id,fecha_r)
VALUES (0,0,0, NOW());




select * from costo;


DROP TABLE IF EXISTS costo;  
CREATE TABLE costo 
( 
	id SERIAL PRIMARY KEY,
	monto TEXT,
	moneda TEXT,
	descripcion TEXT
);

INSERT INTO registro(id,administrador_id, usuario_id,fecha_r)
VALUES (0,0,0, NOW());






select * from paquete;


DROP TABLE IF EXISTS paquete;  
CREATE TABLE paquete 
( 
	id SERIAL PRIMARY KEY,
	titulo TEXT,
	nivel TEXT,
	nombre_archivo TEXT,
	descripcion TEXT,
	nombre_logo TEXT
);

INSERT INTO registro(id,administrador_id, usuario_id,fecha_r)
VALUES (0,0,0, NOW());
---------------------##########################################



select * from curso;
DROP TABLE IF EXISTS curso;  

CREATE TABLE curso 
( 
	id SERIAL PRIMARY KEY,
	
	instructor_id integer,
	paralelo text,
	paquete_id integer,
	
	fecha_inicio text,
	duracion text,
	
	costo_id integer,
	modalidad text,
	descripcion text,

	laboratorio_id integer,
	horario text,
	estado text,
	
	constraint fk_instructor foreign key (instructor_id) REFERENCES instructor (id) ON DELETE CASCADE,
	constraint fk_paquete foreign key (paquete_id) REFERENCES paquete (id) ON DELETE CASCADE,
	constraint fk_laboratorio foreign key (laboratorio_id) REFERENCES laboratorio (id) ON DELETE CASCADE,
	constraint fk_costo foreign key (costo_id) REFERENCES costo (id) ON DELETE CASCADE
	
);



	

DROP TABLE IF EXISTS curso 
CASCADE ;





DROP TABLE IF EXISTS pago;  
CREATE TABLE pago 
( 
	id SERIAL PRIMARY KEY,
	saldo TEXT,
	concepto text,
	pago_total text
);


DROP TABLE IF EXISTS electronico;  
CREATE TABLE electronico 
( 
	id SERIAL PRIMARY KEY,
	codigo_transaccion TEXT,
	fecha text,
	monto text,
	
	pago_id integer,
	constraint fk_electronico
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

DROP TABLE IF EXISTS efectivo;  
CREATE TABLE efectivo 
( 
	id SERIAL PRIMARY KEY,
	pago_efectivo_id text,
	monto TEXT,
	fecha text,
	
	pago_id integer,
	constraint fk_efectivo
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

select * from pago;
select * from electronico;
select * from efectivo;

select * from inscripcion;

DROP TABLE IF EXISTS inscripcion;  
CREATE TABLE inscripcion 
( 
	id SERIAL PRIMARY KEY,
	pago_id integer,
	fecha TEXT,
	estudiante_id integer,
	curso_id integer,
	constraint fk_pago foreign key (pago_id) REFERENCES pago (id),
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id),
	constraint fk_curso foreign key (curso_id) REFERENCES curso (id)
);

select * from recibo;

DROP TABLE IF EXISTS recibo;  
CREATE TABLE recibo 
( 
	id SERIAL PRIMARY KEY,
	nro_recibo text,
	razon_social text,
	nit text,
	fecha TEXT,
	
	pago_id integer,
	estudiante_id integer,
	administrador_id integer,

	constraint fk_pago foreign key (pago_id) REFERENCES pago (id),
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id),
	constraint fk_administrador foreign key (administrador_id) REFERENCES administrador (id)
	
);



----------------------------------------------------------------------------------------------------------------------------------------

DROP TABLE IF EXISTS pago;  
CREATE TABLE pago 
( 
	id SERIAL PRIMARY KEY,
	saldo TEXT,
	concepto text,
	pago_total text
);
select * from pago;
	select *from registro;
ALTER TABLE pago ADD COLUMN token text;
ALTER TABLE pago DROP COLUMN concepto;

DROP TABLE IF EXISTS electronico;  
CREATE TABLE electronico 
( 
	id SERIAL PRIMARY KEY,
	codigo_transaccion TEXT,
	fecha text,
	monto text,
	
	pago_id integer,
	constraint fk_electronico
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

DROP TABLE IF EXISTS efectivo;  
CREATE TABLE efectivo 
( 
	id SERIAL PRIMARY KEY,
	pago_efectivo_id text,
	monto TEXT,
	fecha text,
	
	pago_id integer,
	constraint fk_efectivo
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

select * from pago;
select * from electronico;
select * from efectivo;

select * from inscripcion;

select * from usuario;

select * from estudiante;

delete from estudiante where id=15
	
select *from persona;

DROP TABLE IF EXISTS inscripcion;  
CREATE TABLE inscripcion 
( 
	id SERIAL PRIMARY KEY,
	pago_id integer,
	fecha TEXT,
	estudiante_id integer,
	curso_id integer
	
);

DROP TABLE IF EXISTS recibo;  
CREATE TABLE recibo 
( 
	id SERIAL PRIMARY KEY,
	nro_recibo text,
	razon_social text,
	nit text,
	fecha TEXT,
	
	pago_id integer,
	estudiante_id integer,
	administrador_id integer,

	constraint fk_recibo foreign key (pago_id) REFERENCES pago (id),
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id),
	constraint fk_administrador foreign key (administrador_id) REFERENCES administrador (id)
	
);

select * from curso;

delete from curso where id=5

select * from inscripcion;

delete from inscripcion where curso_id=4





-----------------------------------------------------------------------------------------------
DROP TABLE IF EXISTS pago;  
CREATE TABLE pago 
( 
	id SERIAL PRIMARY KEY,
	saldo TEXT,
	concepto text,
	pago_total text
);
select * from pago;
	select *from registro;
ALTER TABLE pago ADD COLUMN token text;
ALTER TABLE pago DROP COLUMN concepto;

DROP TABLE IF EXISTS electronico;  
CREATE TABLE electronico 
( 
	id SERIAL PRIMARY KEY,
	codigo_transaccion TEXT,
	fecha text,
	monto text,
	
	pago_id integer,
	constraint fk_electronico
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

DROP TABLE IF EXISTS efectivo;  
CREATE TABLE efectivo 
( 
	id SERIAL PRIMARY KEY,
	pago_efectivo_id text,
	monto TEXT,
	fecha text,
	
	pago_id integer,
	constraint fk_efectivo
    foreign key (pago_id) 
    REFERENCES pago (id)
	
);

select * from pago;
select * from electronico;
select * from efectivo;

select * from inscripcion;

DROP TABLE IF EXISTS inscripcion;  
CREATE TABLE inscripcion 
( 
	id SERIAL PRIMARY KEY,
	pago_id integer,
	fecha TEXT,
	estudiante_id integer,
	curso_id integer
	
);

DROP TABLE IF EXISTS recibo;  
CREATE TABLE recibo 
( 
	id SERIAL PRIMARY KEY,
	nro_recibo text,
	razon_social text,
	nit text,
	fecha TEXT,
	
	pago_id integer,
	estudiante_id integer,
	administrador_id integer,

	constraint fk_recibo foreign key (pago_id) REFERENCES pago (id),
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id),
	constraint fk_administrador foreign key (administrador_id) REFERENCES administrador (id)
	
);



---------------------------------------------------------------------------
DROP TABLE IF EXISTS persona;  
CREATE TABLE persona 
( 
	id SERIAL PRIMARY KEY,
	ci TEXT,
	nombre text,
	paterno text,
	materno text,
	sexo text,
	fecha_n date
);
   ALTER TABLE persona
drop COLUMN sexo ;
   ALTER TABLE persona
add COLUMN sexo text;

INSERT INTO persona(id, ci, nombre,paterno,materno)
VALUES (0, '123', 'rafael','rios','lima');

DROP TABLE IF EXISTS usuario;  
CREATE TABLE usuario 
( 
	id SERIAL PRIMARY KEY,
	password TEXT,
	username text,
	email text,
	direccion text,
	celular text,
	persona_id integer REFERENCES persona ON DELETE CASCADE,
	tipo_u text,
	constraint fk_usuario
    foreign key (persona_id) 
    REFERENCES persona (id)
	
);
INSERT INTO usuario(id, password, username,celular,persona_id,tipo_u)
VALUES (0, '123', '123','33333',0,'Administrador');

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

select * from persona;
select * from usuario;
select * from estudiante;
select * from administrador;
select * from registro;
select * from instructor;

delete from usuario where id=2;
delete from persona where id=4;
delete from estudiante where id=1;
delete from administrador where id=0;

DROP TABLE IF EXISTS instructor;  
CREATE TABLE instructor 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	enlace_cv text,
	nro_contrato text,	
	
	constraint fk_instructor
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

DROP TABLE IF EXISTS administrador ;  
CREATE TABLE administrador 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer,
	
	
	constraint fk_administrador
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
INSERT INTO administrador(id, usuario_id)
VALUES (0,0);


select * from registro;
DROP TABLE IF EXISTS registro;  
CREATE TABLE registro 
( 
	id SERIAL PRIMARY KEY,
	administrador_id integer REFERENCES administrador ON DELETE CASCADE,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	fecha_r TEXT,
	
	constraint fk_registro
    foreign key (administrador_id) 
    REFERENCES administrador (id),
	foreign key (usuario_id) 
    REFERENCES usuario (id)
);
INSERT INTO registro(id,administrador_id, usuario_id,fecha_r)
VALUES (0,0,0, NOW());
SELECT CURRENT_DATE;
SELECT CURRENT_TIMESTAMP;
SELECT NOW();

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
----------------------------------------------------------------------------------------------------------------





DROP TABLE IF EXISTS persona;  
CREATE TABLE persona 
( 
	id SERIAL PRIMARY KEY,
	ci TEXT,
	nombre text,
	paterno text,
	materno text,
	sexo smallint,
	fecha_n date
);
   ALTER TABLE persona
add COLUMN fecha_n text;


INSERT INTO persona(id, ci, nombre,paterno,materno)
VALUES (1, '123', 'rafael','rios','lima');

DROP TABLE IF EXISTS usuario;  
CREATE TABLE usuario 
( 
	id SERIAL PRIMARY KEY,
	password TEXT,
	username text,
	email text,
	direccion text,
	celular text,
	persona_id integer REFERENCES persona ON DELETE CASCADE,
	tipo_u text,
	constraint fk_usuario
    foreign key (persona_id) 
    REFERENCES persona (id)
	
);
INSERT INTO usuario(id, password, username,celular,persona_id,tipo_u)
VALUES (1, '123', '123','33333',1,'Administrador');

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

select * from persona;
select * from usuario;
select * from estudiante;
select * from administrador;
select * from estudiante_m;
select * from instructor

DROP TABLE IF EXISTS instructor;  
CREATE TABLE instructor 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	enlace_cv text,
	nro_contrato text,	
	
	constraint fk_instructor
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

DROP TABLE IF EXISTS administrador ;  
CREATE TABLE administrador 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer,
	
	
	constraint fk_administrador
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
INSERT INTO administrador(id, usuario_id)
VALUES (1,1);


select * from registro;
DROP TABLE IF EXISTS registro;  
CREATE TABLE registro 
( 
	id SERIAL PRIMARY KEY,
	administrador_id integer REFERENCES administrador ON DELETE CASCADE,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	fecha_r TEXT,
	
	constraint fk_registro
    foreign key (administrador_id) 
    REFERENCES administrador (id),
	foreign key (usuario_id) 
    REFERENCES usuario (id)
);

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer REFERENCES usuario ON DELETE CASCADE,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
---------------------------------------------------------------------------------------------
DROP TABLE IF EXISTS persona;  
CREATE TABLE persona 
( 
	id SERIAL PRIMARY KEY,
	ci TEXT,
	nombre text,
	paterno text,
	materno text,
	sexo smallint,
	fecha_n date
);
   ALTER TABLE persona
add COLUMN fecha_n text;


INSERT INTO persona(id, ci, nombre,paterno,materno)
VALUES (1, '123', 'rafael','rios','lima');

DROP TABLE IF EXISTS usuario;  
CREATE TABLE usuario 
( 
	id SERIAL PRIMARY KEY,
	password TEXT,
	username text,
	email text,
	direccion text,
	celular text,
	persona_id integer,
	tipo_u text,
	constraint fk_usuario
    foreign key (persona_id) 
    REFERENCES persona (id)
	
);
INSERT INTO usuario(id, password, username,celular,persona_id,tipo_u)
VALUES (1, '123', '123','33333',1,'Administrador');

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

select * from persona;
select * from usuario;
select * from estudiante;
select * from administrador;
select * from estudiante_m;
select * from instructor

DROP TABLE IF EXISTS instructor;  
CREATE TABLE instructor 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer,
	enlace_cv text,
	nro_contrato text,	
	
	constraint fk_instructor
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);

DROP TABLE IF EXISTS administrador;  
CREATE TABLE administrador 
( 
	id SERIAL PRIMARY KEY,
	usuario_id integer,
	
	
	constraint fk_administrador
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
INSERT INTO administrador(id, usuario_id)
VALUES (1,1);


select * from registro;
DROP TABLE IF EXISTS registro;  
CREATE TABLE registro 
( 
	id SERIAL PRIMARY KEY,
	administrador_id integer,
	usuario_id integer,
	fecha_r TEXT,
	
	constraint fk_registro
    foreign key (administrador_id) 
    REFERENCES administrador (id),
	foreign key (usuario_id) 
    REFERENCES usuario (id)
);

DROP TABLE IF EXISTS estudiante;  
CREATE TABLE estudiante 
( 
	id SERIAL PRIMARY KEY,
	nro_registro TEXT,
	usuario_id integer,
	constraint fk_estudiante
    foreign key (usuario_id) 
    REFERENCES usuario (id)
	
);
-----------------------------------------------------------------------------------------------------
select * from administrador;
select * from usuario;


DROP TABLE IF EXISTS administrador;
DROP TABLE IF EXISTS customers;

CREATE TABLE administrador(
   id INT GENERATED ALWAYS AS IDENTITY,
	usuario_id text,
   customer_name VARCHAR(255) NOT NULL,
   PRIMARY KEY(customer_id)
);

CREATE TABLE administrador(
   id INT GENERATED ALWAYS AS IDENTITY,
   usuario_id INT,
   
   PRIMARY KEY(id),
   CONSTRAINT fk_administrador
      FOREIGN KEY(usuario_id) 
	  REFERENCES usuario(id)
	  ON DELETE CASCADE
);


select * from estudiante;
DROP TABLE IF EXISTS estudiante;

CREATE TABLE estudiante(
    id INT GENERATED ALWAYS AS IDENTITY,
    usuario_id INT,
	nro_registro text,
   
   PRIMARY KEY(id),
   CONSTRAINT fk_estudiante
      FOREIGN KEY(usuario_id) 
	  REFERENCES usuario(id)
	  ON DELETE CASCADE
);



select * from instructor;
DROP TABLE IF EXISTS instructor;

CREATE TABLE instructor(
    id INT GENERATED ALWAYS AS IDENTITY,
    usuario_id INT,
	enlace_cv text,
	nro_contrato text,
   
   PRIMARY KEY(id),
   CONSTRAINT fk_instructor
      FOREIGN KEY(usuario_id) 
	  REFERENCES usuario(id)
	  ON DELETE CASCADE
);









CREATE TABLE customers(
   customer_id INT GENERATED ALWAYS AS IDENTITY,
   customer_name VARCHAR(255) NOT NULL,
   PRIMARY KEY(customer_id)
);

CREATE TABLE contacts(
   contact_id INT GENERATED ALWAYS AS IDENTITY,
   customer_id INT,
   contact_name VARCHAR(255) NOT NULL,
   phone VARCHAR(15),
   email VARCHAR(100),
   PRIMARY KEY(contact_id),
   CONSTRAINT fk_customer
      FOREIGN KEY(customer_id) 
	  REFERENCES customers(customer_id)
	  ON DELETE CASCADE
);
---------------------------------------------------------------------------------------------
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(255)
);

CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    name VARCHAR(255)
);

CREATE TABLE student_courses (
    student_course_id SERIAL PRIMARY KEY,
    student_id INT,
    course_id INT,
    CONSTRAINT fk_student_id FOREIGN KEY (student_id) REFERENCES students(student_id),
    CONSTRAINT fk_course_id FOREIGN KEY (course_id) REFERENCES courses(course_id),
    CONSTRAINT uc_student_course UNIQUE (student_id, course_id)
);

--------------------------------------------------------------------------------------------

INSERT INTO public."user"(
	id_user, name, username, password, phone)
	VALUES ('6', 'fff', 'gato@gmail.com', '2222', '4555');

select * from public."user";


----------------------------------------------------################################################

select * from pago;

select * from inscripcion;

select * from persona;

select * from usuario;
select * from estudiante;
select * from instructor;


select * from registro;

select * from instructor;

select * from estudiante;

select * from horario;

select * from curso;

update curso
	set estado='Finalizado'
	where estado='Fin'


select * from laboratorio;

select * from paquete;

select * from inscripcion;

truncate table inscripcion;
truncate table paquete cascade;
truncate table curso cascade;

select * from pago;






select * from curso;
DROP TABLE IF EXISTS curso;  
CREATE TABLE curso 
( 
	id SERIAL PRIMARY KEY,
	
	instructor_id integer,
	paralelo text,
	paquete_id integer,
	
	fecha_inicio text,
	duracion text,
	
	costo_id integer,
	modalidad text,
	descripcion text,

	laboratorio_id integer,
	horario text,
	estado text,
	
	constraint fk_instructor foreign key (instructor_id) REFERENCES instructor (id) ON DELETE CASCADE,
	constraint fk_paquete foreign key (paquete_id) REFERENCES paquete (id) ON DELETE CASCADE,
	constraint fk_laboratorio foreign key (laboratorio_id) REFERENCES laboratorio (id) ON DELETE CASCADE,
	constraint fk_costo foreign key (costo_id) REFERENCES costo (id) ON DELETE CASCADE
	
);



	

DROP TABLE IF EXISTS curso 
CASCADE ;




truncate table historial cascade;

truncate table inscripcion cascade;

truncate table certificado cascade;



select * from inscripcion;

select * from certificado;

select * from historial;

DROP TABLE IF EXISTS historial;  
CREATE TABLE historial 
( 
	id SERIAL PRIMARY KEY,
	
	fecha_evaluacion text,
    nota integer,
    estudiante_id integer,
    curso_id integer,
    fecha_cierre text,
	
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id) ON DELETE CASCADE,
	constraint fk_curso foreign key (curso_id) REFERENCES curso (id) ON DELETE CASCADE
	
);



select * from certificado;

DROP TABLE IF EXISTS certificado;  
CREATE TABLE certificado 
( 
	id SERIAL PRIMARY KEY,

	codigo_certificado text,
    historial_id integer,
	
	
	constraint fk_historial foreign key (historial_id) REFERENCES historial (id) ON DELETE CASCADE
		
);




select * from descarga;

DROP TABLE IF EXISTS descarga;  
CREATE TABLE descarga 
( 
	id SERIAL PRIMARY KEY,
	fecha text,
    estudiante_id integer,
    certificado_id integer,
		
	constraint fk_estudiante foreign key (estudiante_id) REFERENCES estudiante (id) ON DELETE CASCADE,
	constraint fk_certificado foreign key (certificado_id) REFERENCES certificado (id) ON DELETE CASCADE
	
);







