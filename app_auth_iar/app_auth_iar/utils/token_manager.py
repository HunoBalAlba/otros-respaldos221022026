# # utils/token_manager.py
# import secrets
# import datetime
# from typing import Optional
# import redis
# import os
# from dotenv import load_dotenv

# load_dotenv()

# class TokenManager:
#     def __init__(self):
#         self.redis_client = redis.Redis(
#             host=os.getenv('REDIS_HOST', 'localhost'),
#             port=int(os.getenv('REDIS_PORT', 6379)),
#             db=0,
#             decode_responses=True
#         )
#         self.token_expiry = 1800  # 30 minutos en segundos

#     def generate_token(self, email: str) -> str:
#         """Genera un token y lo almacena en Redis."""
#         token = secrets.token_hex(16)
#         self.redis_client.setex(f"reset_token:{token}", self.token_expiry, email)
#         return token

#     def validate_token(self, token: str) -> Optional[str]:
#         """Valida el token y retorna el email asociado."""
#         key = f"reset_token:{token}"
#         email = self.redis_client.get(key)
#         if email:
#             # Obtener tiempo restante
#             ttl = self.redis_client.ttl(key)
#             if ttl > 0:
#                 return email
#         return None

#     def get_token_expiry_time(self, token: str) -> int:
#         """Retorna el tiempo restante del token en segundos."""
#         return self.redis_client.ttl(f"reset_token:{token}")

#     def invalidate_token(self, token: str):
#         """Invalida un token después de su uso."""
#         self.redis_client.delete(f"reset_token:{token}")
