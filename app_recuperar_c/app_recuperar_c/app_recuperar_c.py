import reflex as rx
import math
#import os
#from dotenv import load_dotenv
import re
#load_dotenv()



from sqlmodel import Relationship,Field, create_engine, Session,select,and_
from datetime import datetime, timedelta
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from uuid import UUID, uuid4

import asyncio
#########################################################################
import uuid
from datetime import datetime
import sqlmodel
import reflex as rx
from typing import Optional, List

from .modelos import Persona,Usuario,TokenRecuperacion,RecuperarCrearCuenta

from .conexion import engine

from rxconfig import config
TIMER_SECONDS = config.a_token_expiration_seconds
nombre_apk=config.app_name

SMTP_SERVER=config.SMTP_SERVER
SMTP_PORT=config.SMTP_PORT
EMAIL_SENDER=config.EMAIL_SENDER
EMAIL_PASSWORD=config.EMAIL_PASSWORD
#engine = create_engine(f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")
#TIMER_SECONDS = int(os.getenv('TOKEN_EXPIRATION_SECONDS', '59'))

# EstadoRecuperacion principal
class EstadoRecuperacion(rx.State):
    """Estado de la aplicación de recuperación de contraseña."""
    # Variables de estado
    correo: str = ""
    token: str = ""
    nueva_contrasena: str = ""
    confirmar_contrasena: str = ""
    mensaje_error: str = ""
    mensaje_exito: str = ""
    token_enviado: bool = False
    token_verificado: bool = False
    tiempo_restante: int = 0

    mensaje_token_enviado=""

    enviando_correo:bool=False
    mensaje_proceso: str = ""

    """El estado del cronómetro."""
    time_remaining: timedelta = timedelta(seconds=TIMER_SECONDS)
    is_running: bool = False
    _task_running: bool = False
    total_time: int = TIMER_SECONDS

    recuperar_contrasena: bool=False

    def enviar_correo(self, correo: str, token: str)->bool:
        """Envía el correo con el token de recuperación."""
        try:
            # Configuración SMTP desde variables de entorno
            servidor_smtp = SMTP_SERVER
            puerto_smtp = SMTP_PORT
            correo_emisor = EMAIL_SENDER
            contrasena = EMAIL_PASSWORD

            # Crear mensaje
            mensaje = MIMEMultipart('alternative')
            mensaje["From"] = correo_emisor
            mensaje["To"] = correo
            mensaje["Subject"] = "Código de recuperación de contraseña"

            # HTML con estilos modernos
            html = f"""
                <html>
                <head>
                    <style>
                        body {{
                            font-family: Arial, sans-serif;
                            line-height: 1.6;
                            color: #333333;
                            max-width: 600px;
                            margin: 0 auto;
                            padding: 20px;
                        }}
                        .container {{
                            background-color: #ffffff;
                            border-radius: 10px;
                            padding: 30px;
                            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                        }}
                        .header {{
                            text-align: center;
                            margin-bottom: 30px;
                        }}
                        .institution-name {{
                            font-size: 48px;
                            font-weight: bold;
                            color: #1a365d;
                            margin-bottom: 10px;
                        }}
                        .institution-description {{
                            font-size: 16px;
                            color: #4a5568;
                            margin-bottom: 20px;
                            line-height: 1.4;
                        }}
                        .token {{
                            font-size: 36px;
                            font-weight: bold;
                            text-align: center;
                            color: #2b6cb0;
                            padding: 20px;
                            background-color: #ebf8ff;
                            border-radius: 8px;
                            margin: 20px 0;
                            letter-spacing: 5px;
                        }}
                        .footer {{
                            text-align: center;
                            color: #666666;
                            font-size: 12px;
                            margin-top: 30px;
                        }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <div class="header">
                            <div class="institution-name">LASIN</div>
                            <div class="institution-description">
                                Plataforma de Seguimiento Académico del Laboratorio Superior de Informática (LASIN)
                            </div>
                        </div>
                        
                        <p>Hola,</p>
                        
                        <p>Has solicitado un código para {self.mensaje_token_enviado}. Aquí está tu código de verificación:</p>
                        
                        <div class="token">
                            {token}
                        </div>
                        
                        <p>Este código expirará en {TIMER_SECONDS} segundos por razones de seguridad.</p>
                        
                        <p>Si no has solicitado este código, puedes ignorar este correo.</p>
                        
                        <div class="footer">
                            <p>Este es un correo automático, por favor no respondas a este mensaje.</p>
                            <p>© 2025 LASIN. Todos los derechos reservados.</p>
                        </div>
                    </div>
                </body>
                </html>
                """
            # Versión texto plano como alternativa
            texto = f"""
            Recuperación de Contraseña

            Tu código de verificación es: {token}

            Este código expirará en 10 minutos.

            Si no has solicitado este código, puedes ignorar este correo.
            """

            # Adjuntar ambas versiones
            #parte_texto = MIMEText(texto, 'plain')
            parte_html = MIMEText(html, 'html')

            #mensaje.attach(parte_texto)
            mensaje.attach(parte_html)

            # Enviar correo
            with smtplib.SMTP(servidor_smtp, puerto_smtp) as servidor:
                servidor.starttls()
                servidor.login(correo_emisor, contrasena)
                servidor.send_message(mensaje)
                print(f"***********   envio de correo *******  Se ha enviado un token al correo: {correo}")
                return True

        except Exception as e:
            print(f"Error al enviar el correo: {str(e)}")
            return False

    @rx.event(background=True)
    async def enviar_token_recuperacion(self):
        #self.correo=self.correo.strip()
        """Genera y envía el token de recuperación."""
        async with self:
            self.correo=self.correo.strip()
            self.enviando_correo = True
            self.mensaje_proceso = "Enviando código de verificación..."

            # Iniciar el temporizador cuando se envía el token
            self.time_remaining = timedelta(seconds=TIMER_SECONDS)
            self.is_running = True

        try:
            #Verificar formato del correo
            if not self._validar_formato_correo(self.correo):
                async with self:
                    self.mensaje_error = "Formato de correo inválido"
                    self.enviando_correo = False
                    self.is_running = False
                    self.reset_state()
                yield rx.toast.error(f"{self.mensaje_error}")

            with Session(engine) as sesion:
                # Verificar Usuario
                print("veificando si existen")

                results = sesion.query(Usuario).filter(
                    Usuario.correo == self.correo
                ).first()

                
                if not results:
                    async with self:
                        self.enviando_correo = False
                        self.mensaje_error = "Correo no encontrado en la base de datos"
                        yield rx.toast.error(f"{self.mensaje_error}")
                        
                        return
                    
                # uu_tt=Usuario()
                # uuuu=Usuario()
                # for usuario_temp, uu in results:
                #     uu_tt=usuario_temp
                #     uuuu=uu
                #     print("usuario_temp :", usuario_temp, "usuario :", uu)
                #usuario = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
                #usuario.contrasena = self.nueva_contrasena  # Aquí deberías hashear la contraseña




                usuarioo = results
                #usuarioo=uu_tt
                
                async with self:
                    self.mensaje_token_enviado="recuperar tu contraseña"

                token = ''.join(random.choices('0123456789', k=6))
                segundos_expiracion = int(TIMER_SECONDS)
                expiracion = datetime.now() + timedelta(seconds=segundos_expiracion)

                #expiracion = datetime.now() + timedelta(minutes=5)
                

                token_recuperacion = TokenRecuperacion(
                    #usuario_id=usuarioo.id,
                    token=token,
                    fecha_creacion=datetime.now(),
                    fecha_expiracion=expiracion,
                    usado=False
                )
                sesion.add(token_recuperacion)
                sesion.commit()
                print(f"tokennnnnnnnnnnnnn :   {token}")
###############------------------------------------------------------------------------------------------------------------------------------------------------------------
                token_rec = sesion.query(TokenRecuperacion).where(and_(TokenRecuperacion.token == token , TokenRecuperacion.usado==False)
                ).first()
                recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)
                sesion.add(recuperar_cuenta)
                sesion.commit()
                # Simular delay para mejor UX
                await asyncio.sleep(1)

                if self.enviar_correo(self.correo, token):
                    print("correo enviado")
                else:
                    print(f"error al enviar el token al correo : {self.correo}")
                async with self:
                    self.token_enviado = True
                    self.mensaje_exito = "Token enviado al correo"
                    yield rx.toast.success(f"{self.mensaje_exito}")
                    yield EstadoRecuperacion.update_timer  # Iniciar el temporizador

        except Exception as e:
            async with self:
                self.is_running = False
                self.reset_state()
                self.mensaje_error = "Error al enviar correo"
                yield rx.toast.error(f"{self.mensaje_error}")
                
        finally:
            async with self:
                self.enviando_correo = False
                self.mensaje_proceso = ""


################################################################

    @rx.event(background=True)
    async def update_timer(self):
        """Actualiza el cronómetro cada segundo."""
        # Verificar el EstadoRecuperacion inicial fuera del contexto
        async with self:
            if not self.is_running:
                self._task_running = False
                return
            self._task_running = True

        while True:
            # Realizar la verificación del tiempo fuera del contexto
            should_stop = False
            async with self:
                if not self.is_running or self.time_remaining.total_seconds() <= 0:
                    should_stop = True
                    self._task_running = False
                    if self.time_remaining.total_seconds() <= 0:
                        self.token_enviado = False
                        if not self.token_verificado:
                            self.reset_state()
                            yield rx.toast.warning("¡Código expirado! Solicite uno nuevo.")
                    break

                # Actualizar el tiempo
                self.time_remaining -= timedelta(seconds=1)

            # Esperar fuera del contexto
            await asyncio.sleep(1)

    @rx.event(background=True)
    async def start_timer(self):
        """Inicia el temporizador."""
        async with self:
            if not self.is_running:
                self.is_running = True
                self.time_remaining = timedelta(seconds=TIMER_SECONDS)
                return EstadoRecuperacion.update_timer

###########################################################################    registro con envio de token a email          ###########################
    @rx.event(background=True)
    async def registrar_enviar_token_verificacion(self):
        
        """Genera y envía el token de verificacion para el registro."""
        # Leer EstadoRecuperacions necesarios dentro del contexto
        async with self:
            self.correo=self.correo.strip()
            self.enviando_correo = True
            self.mensaje_proceso = "Verificando correo..."
            correo_actual = self.correo  # Capturar el correo actual
        
        try:
            with Session(engine) as sesion:
                # Verificaciones fuera del contexto
                usuario_existente = sesion.query(Usuario).filter(
                    Usuario.correo == correo_actual
                ).first()

                if usuario_existente:
                    async with self:
                        self.mensaje_error = "El correo ya está registrado"
                        self.enviando_correo = False
                    return rx.toast.error("El correo ya está registrado")
                
                #Verificar formato del correo
                if not self._validar_formato_correo(self.correo):
                    async with self:
                        self.mensaje_error = "Formato de correo inválido"
                        self.enviando_correo = False
                    return rx.toast.error(f"{self.mensaje_error}")

                # Generar token y procesar
                token = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=6))
                async with self:
                    self.mensaje_token_enviado="crear una cuenta"
                segundos_expiracion = int(TIMER_SECONDS)
                expiracion = datetime.now() + timedelta(seconds=segundos_expiracion)
                print(token)
                # Enviar correo fuera del contexto
                envio_exitoso = await self._enviar_correo_verificacion(correo_actual, token, expiracion)
                
                if not envio_exitoso:
                    async with self:
                        self.enviando_correo = False
                        self.mensaje_error = "Error al enviar el correo"
                        print(self.mensaje_error)
                    return rx.toast.error("Error al enviar el correo")

        except Exception as e:
            print(f"Error: {str(e)}")
            async with self:
                self.token_enviado = False
                self.mensaje_error = "Error al procesar la solicitud"
                print(self.mensaje_error)
                self.enviando_correo = False
            return rx.toast.error("Error al procesar la solicitud")

        # Actualizar EstadoRecuperacion final
        async with self:
            self.enviando_correo = False
            self.mensaje_proceso = ""
            return EstadoRecuperacion.start_timer
######################################################################################################################


            
    def _validar_formato_correo(self, correo: str) -> bool:
        """Valida el formato del correo electrónico."""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(patron, correo))

    async def _enviar_correo_verificacion(self, correo: str, token: str, expiracion:datetime):
        """Envía el correo de verificación."""
        if self.enviar_correo(self.correo, token):
            #async with self:
                # Iniciar el temporizador cuando se envía el token
                #self.time_remaining = timedelta(seconds=TIMER_SECONDS)
                #self.is_running = True
                #self.update_timer  # Iniciar el temporizador

            try:
                with Session(engine) as sesion:

                    # perona_nueva=Persona(ci=self.correo,nombres="Nombres",paterno="Paterno",materno="Materno",genero="Sin definir")
                    # sesion.add(perona_nueva)
                    # persona_reciente = sesion.query(Persona).filter(Persona.ci == self.correo).first()
                    
                    
                    # usuario_Nuevo=Usuario(tipo_usuario="Estudiante", persona_id=persona_reciente.id,correo=self.correo,contrasena="contrasena",esta_activo=True)
                    # sesion.add(usuario_Nuevo)
                    # sesion.commit()

                    # # asignando id de quien modifico el tipo de usuario

                    # usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
                    # usuario_reciente.administrador_id=usuario_reciente.id
                    # ### guardando token de verificacion
                    token_verificacion = TokenRecuperacion(
                        #usuario_id=usuario_reciente.id,
                        token=token,
                        fecha_creacion=datetime.now(),
                        fecha_expiracion=expiracion,
                        usado=False
                    )
                    #sesion.add(usuario_reciente)
                    sesion.add(token_verificacion)
                    sesion.commit()
                    #sesion.refresh(usuario_reciente)
                    
                    
                    # Crear token de verificación
                    

                    async with self:
                        self.token_enviado = True
                        self.mensaje_exito = "Se ha enviado un código de verificación a tu correo"
                        
                    return rx.toast.success(f"{self.mensaje_exito}")

            except Exception as e:
                print(f"error: {str(e)}")
                async with self:
                    self.token_enviado = False 
                    self.mensaje_error = "Error al procesar la solicitud"
                return rx.toast.error(f"{self.mensaje_error}")
        else:
            async with self:
                self.is_running = False
        
        await asyncio.sleep(1)  # Simulación de envío

    @rx.event
    async def verificar_token(self):
        """Verifica si el token ingresado es válido."""
        with Session(engine) as sesion:
            registro_token = (
                sesion.query(TokenRecuperacion)
                .join(RecuperarCrearCuenta)
                .filter(RecuperarCrearCuenta.token_recuperacion_id == TokenRecuperacion.id)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            # recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)

            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            


            if not registro_token:
                print("token invalido")
                self.mensaje_error = "Token inválido"
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            if datetime.now() > registro_token.fecha_expiracion:

                self.mensaje_error = "Token expirado"
                
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            self.token_verificado = True
            #self._task_running = False
            #async with self:
            
            self.is_running = False
            self._task_running = False
            #self.reset_state()
            print("Token verificado correctamente")
            self.mensaje_exito = "Token verificado correctamente"
            yield rx.toast.success(f"{self.mensaje_exito}")
    
    @rx.event
    async def verificar_token_registro_cuenta(self):
        """Verifica si el token ingresado es válido."""
        with Session(engine) as sesion:
            registro_token = (
                sesion.query(TokenRecuperacion)
                #.join(RecuperarCrearCuenta)
                #.filter(RecuperarCrearCuenta.token_recuperacion_id == TokenRecuperacion.id)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            # recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)

            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            


            if not registro_token:
                print("token invalido")
                self.mensaje_error = "Token inválido"
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            if datetime.now() > registro_token.fecha_expiracion:

                self.mensaje_error = "Token expirado"
                
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            self.token_verificado = True
            #self._task_running = False
            #async with self:
            
            self.is_running = False
            self._task_running = False
            #self.reset_state()
            print("Token verificado correctamente")
            self.mensaje_exito = "Token verificado correctamente"
            yield rx.toast.success(f"{self.mensaje_exito}")

    @rx.event
    async def cambiar_contrasena(self):
        """Cambia la contraseña del Usuario."""
        if self.nueva_contrasena != self.confirmar_contrasena:
            self.mensaje_error = "Las contraseñas no coinciden"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        if len(self.nueva_contrasena) < 8:
            self.mensaje_error = "La contraseña debe tener al menos 8 caracteres"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        with Session(engine) as sesion:
            usuario = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
            usuario.contrasena = self.nueva_contrasena  # Aquí deberías hashear la contraseña

            # Marcar token como usado
            registro_token = (
                sesion.query(TokenRecuperacion)
                .join(RecuperarCrearCuenta)
                .filter(RecuperarCrearCuenta.usuario_id == usuario.id)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            registro_token.usado = True
            sesion.add(usuario)
            sesion.add(registro_token)  
            sesion.commit()
            sesion.refresh(registro_token)

            print(f"  usuario: {self.correo}     token actualizado: {self.token}")
            print("Contraseña actualizada exitosamente")
            self.mensaje_exito = "Contraseña actualizada exitosamente"
            yield rx.toast.success(f"{self.mensaje_exito}")
            self.reset_state()

    @rx.event
    async def crear_contrasena(self):
        """Cambia la contraseña del Usuario."""
        if self.nueva_contrasena != self.confirmar_contrasena:
            self.mensaje_error = "Las contraseñas no coinciden"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        if len(self.nueva_contrasena) < 8:
            self.mensaje_error = "La contraseña debe tener al menos 8 caracteres"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        with Session(engine) as sesion:

            ####################################


            perona_nueva=Persona(ci=self.correo,nombres="Nombres",paterno="Paterno",materno="Materno",genero="Sin definir")
            sesion.add(perona_nueva)
            persona_reciente = sesion.query(Persona).filter(Persona.ci == self.correo).first()
                    
                    
            usuario_Nuevo=Usuario(tipo_usuario="Estudiante", persona_id=persona_reciente.id,correo=self.correo,contrasena="contrasena",esta_activo=True)
            sesion.add(usuario_Nuevo)
            sesion.commit()

                    # asignando id de quien modifico el tipo de usuario

            usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
            usuario_reciente.administrador_id=usuario_reciente.id
            ###########################################
            #usuario = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
            usuario_reciente.contrasena = self.nueva_contrasena  # Aquí deberías hashear la contraseña

            # Marcar token como usado
            registro_token = (
                sesion.query(TokenRecuperacion)
                #.join(RecuperarCrearCuenta)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuario_reciente.id,token_recuperacion_id=registro_token.id)

            registro_token.usado = True
            sesion.add(recuperar_cuenta)
            sesion.add(usuario_reciente)
            sesion.add(registro_token)
            sesion.commit()
            sesion.refresh(usuario_reciente)
            

            

            #sesion.commit()
            print(f"  usuario: {self.correo}     token : {self.token}")
            
            self.mensaje_exito = "Felicidades!. Se a creado la cuenta exitosamente"
            print(self.mensaje_exito)
            yield rx.toast.success(f"{self.mensaje_exito}")
            self.reset_state()

    def reset_state(self):
        #"""Reinicia el EstadoRecuperacion."""
        self.correo = ""
        self.token = ""
        self.nueva_contrasena = ""
        self.confirmar_contrasena = ""
        self.mensaje_error = ""
        self.mensaje_exito = ""
        self.token_enviado = False
        self.token_verificado = False

        self.enviando_correo=False

        self.is_running = False
        self._task_running = False

    @rx.var
    def progress_value(self) -> int:
        return math.ceil((self.time_remaining.total_seconds() / self.total_time) * 100)

    @rx.var
    def format_time(self) -> str:
        seconds = int(self.time_remaining.total_seconds())
        return f"{seconds:02d}"

    @rx.var
    def progress_color(self) -> str:
        percentage = self.progress_value
        if percentage > 60:
            return "green"
        elif percentage > 30:
            return "yellow"
        return "red"



    @rx.event
    def pause_timer(self):
        self.is_running = False

    @rx.event
    def reset_timer(self):
        self.is_running = False
        self.time_remaining = timedelta(seconds=TIMER_SECONDS)


def timer_display():
    return rx.vstack(
        rx.cond(
            EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.fragment(
                rx.text(f"Código válido por: {EstadoRecuperacion.format_time} segundos"),
                rx.progress(
                    value=EstadoRecuperacion.progress_value,
                    color_scheme=EstadoRecuperacion.progress_color,
                    width="100%",
                    height="5px",
                ),
            ),
            rx.fragment(
                rx.cond(
                    ~EstadoRecuperacion.token_enviado,
                    rx.fragment(
                        rx.text("Ingrese su correo y solicite un código"),
                    ),
                ),
                
                
            ),
            
        ),
        spacing="2",
    )
###########################################################################    registro con envio de token a email
def registrar_con_email_autenticado():
    """Página principal de recuperación de contraseña."""
    return rx.vstack(
        #rx.heading("Recuperación de Contraseña"),
        rx.heading("Registrar usuario"),

        # Paso 1: Ingresar correo
        rx.cond(
            True,
            #~EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Ingresa tu correo electrónico",
                    on_change=EstadoRecuperacion.set_correo,
                    disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                    value=EstadoRecuperacion.correo
                ),
                rx.hstack(
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                        rx.hstack(
                            
                            rx.button(
                                rx.spinner(),
                                "Enviando...",
                                disabled=True,
                                color_scheme="grass",
                            ),
                        ),
                        rx.button(
                            "Enviar código",
                            disabled=EstadoRecuperacion.token_enviado,
                            on_click=EstadoRecuperacion.registrar_enviar_token_verificacion,
                            color_scheme="grass",
                        ),
                    ),
                ),
                timer_display(),  # Agregamos el temporizador aquí
                rx.cond(
                    EstadoRecuperacion.enviando_correo,
                    rx.text(EstadoRecuperacion.mensaje_proceso),
                ),
            ),
        ),

        # Paso 2: Verificar token
        rx.cond(
            True,
            #EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.hstack(
                #rx.text(EstadoRecuperacion.texto_temporizador),
                # rx.text("aqui va un cronomerto"),
                # timer_display(),
                rx.input(
                    placeholder="Ingresa el código de verificación",
                    on_change=EstadoRecuperacion.set_token,
                    disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                    value=EstadoRecuperacion.token
                    #disabled=EstadoRecuperacion.token_verificado,
                ),

                rx.button(
                    "Verificar código",
                    on_click=EstadoRecuperacion.verificar_token_registro_cuenta,
                    
                    disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                    #disabled=EstadoRecuperacion.token_verificado,
                ),
            ),
        ),

        # Paso 3: Cambiar contraseña
        rx.cond(
            EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Nueva contraseña",
                    on_change=EstadoRecuperacion.set_nueva_contrasena,
                ),
                rx.input(
                    placeholder="Confirmar nueva contraseña",
                    on_change=EstadoRecuperacion.set_confirmar_contrasena,
                ),
                rx.button(
                    "Crear cuenta",
                    on_click=EstadoRecuperacion.crear_contrasena,
                ),
            ),
        ),
        rx.box(
            rx.link(
                "Olvide mi contraseña!",
                href="/recuperar_c",
                on_click=EstadoRecuperacion.reset_state()
            ),

        ),


        width="100%",
        max_width="400px",
        spacing="4",
    )

def recuperar_contrasena():
    """Página principal de recuperación de contraseña."""
    return rx.vstack(
        rx.heading("Recuperación de Contraseña"),
        #rx.heading("Registrar usuario"),

        # Paso 1: Ingresar correo
        rx.cond(
            #True,
            ~EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Ingresa tu correo electrónico",
                    on_change=EstadoRecuperacion.set_correo,
                    disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                    value=EstadoRecuperacion.correo
                ),
                rx.hstack(
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                        rx.hstack(
                            
                            rx.button(
                                rx.spinner(),
                                "Enviando...",
                                disabled=True,
                                color_scheme="grass",
                            ),
                        ),
                        rx.button(
                            "Enviar código",
                            disabled=EstadoRecuperacion.token_enviado,
                            on_click=EstadoRecuperacion.enviar_token_recuperacion,
                            color_scheme="grass",
                        ),
                    ),
                ),
                timer_display(),  # Agregamos el temporizador aquí
                rx.cond(
                    EstadoRecuperacion.enviando_correo,
                    rx.text(EstadoRecuperacion.mensaje_proceso),
                ),
            ),
        ),

        # Paso 2: Verificar token
        rx.cond(
            #True,
            EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.hstack(
                #rx.text(EstadoRecuperacion.texto_temporizador),
                # rx.text("aqui va un cronomerto"),
                # timer_display(),
                rx.input(
                    placeholder="Ingresa el código de verificación",
                    on_change=EstadoRecuperacion.set_token,
                    disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                    value=EstadoRecuperacion.token
                    #disabled=EstadoRecuperacion.token_verificado,
                ),

                rx.button(
                    "Verificar código",
                    on_click=EstadoRecuperacion.verificar_token,
                    
                    disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                    #disabled=EstadoRecuperacion.token_verificado,
                ),
            ),
        ),

        # Paso 3: Cambiar contraseña
        rx.cond(
            EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Nueva contraseña",
                    on_change=EstadoRecuperacion.set_nueva_contrasena,
                ),
                rx.input(
                    placeholder="Confirmar nueva contraseña",
                    on_change=EstadoRecuperacion.set_confirmar_contrasena,
                ),
                rx.button(
                    "Actualizar contraseña",
                    on_click=EstadoRecuperacion.cambiar_contrasena,
                ),
            ),
        ),
        rx.box(
            rx.link(
                "Crear una cuenta",
                href="/registrar",
                on_click=EstadoRecuperacion.reset_state()
            ),
        ),
        


        width="100%",
        max_width="400px",
        spacing="4",
    )

from .login import login_form

app = rx.App()
app.add_page(login_form,route="/")
app.add_page(recuperar_contrasena,route="/recuperar_c")
app.add_page(registrar_con_email_autenticado,route="/registrar")
