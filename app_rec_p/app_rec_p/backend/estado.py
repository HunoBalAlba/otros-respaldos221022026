import reflex as rx
from datetime import datetime
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from sqlmodel import select, Session
from ..config import Configuracion
from ..models.modelos import Usuario
from ..backend.conexion import engine

class EstadoRecuperacionClave(rx.State):
    """Estado para manejar la recuperación de contraseña"""
    
    # Variables de estado
    correo: str = ""
    token: str = ""
    nueva_contrasena: str = ""
    confirmar_contrasena: str = ""
    token_enviado: bool = False
    mensaje_error: str = ""
    mensaje_exito: str = ""
    tiempo_restante: int = 0
    
    # Estados de carga
    enviando_correo: bool = False
    validando_token: bool = False
    cambiando_contrasena: bool = False
    contrasena_visible: bool = False

    def generar_token(self) -> str:
        """Genera un token numérico de 6 dígitos"""
        return str(random.randint(100000, 999999))

    def calcular_tiempo_restante(self, expiracion: datetime) -> int:
        """Calcula el tiempo restante del token en segundos"""
        ahora = datetime.now()
        diferencia = expiracion - ahora
        return max(0, int(diferencia.total_seconds()))

    def actualizar_tiempo_restante(self):
        """Actualiza el tiempo restante del token"""
        with Session(engine) as sesion:
            usuario = sesion.exec(
                select(Usuario).where(Usuario.correo == self.correo)
            ).first()
            if usuario and usuario.token_expiracion:
                self.tiempo_restante = self.calcular_tiempo_restante(usuario.token_expiracion)

    def enviar_correo_recuperacion(self):
        """Envía el correo con el token de recuperación"""
        self.enviando_correo = True
        try:
            if not self.correo:
                self.mensaje_error = "Por favor ingrese un correo electrónico"
                return

            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(Usuario.correo == self.correo)
                ).first()
                
                if not usuario:
                    self.mensaje_error = "Correo no encontrado"
                    return

                if usuario.intentos_recuperacion >= Configuracion.MAX_INTENTOS:
                    if usuario.ultimo_intento:
                        tiempo_transcurrido = datetime.now() - usuario.ultimo_intento
                        if tiempo_transcurrido < Configuracion.VENTANA_INTENTOS:
                            self.mensaje_error = "Demasiados intentos. Por favor espere."
                            return

                self.token = self.generar_token()
                usuario.token_recuperacion = self.token
                usuario.token_expiracion = datetime.now() + Configuracion.DURACION_TOKEN
                usuario.intentos_recuperacion += 1
                usuario.ultimo_intento = datetime.now()
                print(f"se generado el token:  {self.token}")
                try:
                    self.enviar_correo(usuario.correo, self.token)
                    sesion.commit()
                    self.token_enviado = True
                    self.mensaje_exito = "Código enviado correctamente"
                    self.actualizar_tiempo_restante()
                    
                except Exception as e:
                    self.mensaje_error = f"Error al enviar correo: {str(e)}"
        finally:
            self.enviando_correo = False

    def validar_token(self):
        """Valida el token ingresado"""
        self.validando_token = True
        try:
            if not self.token:
                self.mensaje_error = "Por favor ingrese el código"
                return False

            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(
                        Usuario.correo == self.correo,
                        Usuario.token_recuperacion == self.token
                    )
                ).first()

                if not usuario:
                    self.mensaje_error = "Código inválido"
                    return False

                if datetime.now() > usuario.token_expiracion:
                    self.mensaje_error = "El código ha expirado"
                    return False

                return True
        finally:
            self.validando_token = False

    def cambiar_contrasena(self):
        """Cambia la contraseña del usuario"""
        self.cambiando_contrasena = True
        try:
            if not self.validar_token():
                return

            if not self.nueva_contrasena:
                self.mensaje_error = "Por favor ingrese la nueva contraseña"
                return

            if self.nueva_contrasena != self.confirmar_contrasena:
                self.mensaje_error = "Las contraseñas no coinciden"
                return

            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(Usuario.correo == self.correo)
                ).first()
                
                if usuario:
                    usuario.contrasena_hash = self.hashear_contrasena(self.nueva_contrasena)
                    usuario.token_recuperacion = None
                    usuario.token_expiracion = None
                    usuario.intentos_recuperacion = 0
                    
                    sesion.commit()
                    
                    self.mensaje_exito = "Contraseña actualizada correctamente"
                    self.limpiar_campos()
        finally:
            self.cambiando_contrasena = False

    def enviar_correo(self, correo: str, token: str):
        """Envía el correo con el token"""
        if not all([correo, token, Configuracion.SMTP_USUARIO, Configuracion.SMTP_CLAVE]):
            raise ValueError("Faltan datos necesarios para enviar el correo")

        mensaje = MIMEMultipart()
        mensaje['Subject'] = 'Código de Recuperación de Contraseña'
        mensaje['From'] = Configuracion.SMTP_USUARIO
        mensaje['To'] = correo

        try:
            minutos_expiracion = int(Configuracion.DURACION_TOKEN.total_seconds() / 60)
            if minutos_expiracion <= 0:
                raise ValueError("La duración del token debe ser positiva")
        except AttributeError:
            raise ValueError("DURACION_TOKEN debe ser un objeto timedelta")

        body = f"""
        Estimado usuario,

        Has solicitado recuperar tu contraseña.
        Tu código de recuperación es: {token}
        Este código expirará en {minutos_expiracion} minutos.

        Si no solicitaste este código, puedes ignorar este correo.

        Saludos,
        El equipo de soporte
        """
        mensaje.attach(MIMEText(body, "plain"))

        try:
            with smtplib.SMTP(Configuracion.SMTP_HOST, Configuracion.SMTP_PORT) as servidor:
                servidor.starttls()
                servidor.login(Configuracion.SMTP_USUARIO, Configuracion.SMTP_CLAVE)
                servidor.sendmail(
                    Configuracion.SMTP_USUARIO,
                    correo, 
                    mensaje.as_string()
                )
        except smtplib.SMTPException as e:
            raise Exception(f"Error SMTP al enviar correo: {str(e)}")
        except Exception as e:
            raise Exception(f"Error inesperado al enviar correo: {str(e)}")

    def limpiar_campos(self):
        """Limpia los campos del formulario"""
        self.token = ""
        self.nueva_contrasena = ""
        self.confirmar_contrasena = ""
        self.token_enviado = False
        self.tiempo_restante = 0

    def toggle_ver_contrasena(self):
        """Alterna la visibilidad de la contraseña"""
        self.contrasena_visible = not self.contrasena_visible
    
    def format_time(self) -> str:
        """Formatea el tiempo en formato mm:ss"""
        minutes = self.tiempo_restante // 60
        remaining_seconds = self.tiempo_restante % 60
        return f"Tiempo restante: {minutes:02d}:{remaining_seconds:02d}"