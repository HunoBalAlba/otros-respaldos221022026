from sqlmodel import select
from ..models.usuario_model import Usuario, obtener_sesion
from passlib.context import CryptContext

# Configurar el contexto de cifrado para contraseñas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Función para verificar la contraseña
def verificar_contraseña(contraseña_plana, contraseña_hash):
    return pwd_context.verify(contraseña_plana, contraseña_hash)

# Función para hashear la contraseña
def hashear_contraseña(contraseña):
    return pwd_context.hash(contraseña)

# Función para registrar un nuevo usuario
def registrar_usuario(ci,
                      nombres,
                      primer_apellido,
                      segundo_apellido,
                        email, 
                        contraseña,
                        tipo_usuario):
    with obtener_sesion() as sesion:
        usuario_existente = sesion.exec(select(Usuario).where(Usuario.email == email)).first()
        if usuario_existente:
            return False  # El usuario ya existe
        nuevo_usuario = Usuario(
            ci=ci,
            nombres=nombres,
            primer_apellido=primer_apellido,
            segundo_apellido=segundo_apellido,

            email=email,
            contraseña=hashear_contraseña(contraseña),
            tipo_usuario=tipo_usuario
        )
        sesion.add(nuevo_usuario)
        sesion.commit()
        return True

# Función para autenticar un usuario
def autenticar_usuario(email, contraseña):
    with obtener_sesion() as sesion:
        usuario = sesion.exec(select(Usuario).where(Usuario.email == email)).first()
        if not usuario or not verificar_contraseña(contraseña, usuario.contraseña):
            return None  # Autenticación fallida
        return usuario