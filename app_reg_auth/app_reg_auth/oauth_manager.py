import reflex as rx
from datetime import datetime
from typing import Optional
from .models import OAuthAccount, User

class OAuthManager(rx.State):
    def store_oauth_token(
        self, 
        user: User, 
        provider: str,
        oauth_id: str,
        access_token: str,
        refresh_token: Optional[str] = None,
        expires_at: Optional[datetime] = None
    ) -> OAuthAccount:
        with rx.session() as session:
            oauth_account = session.exec(
                OAuthAccount.select().where(
                    OAuthAccount.user_id == user.id,
                    OAuthAccount.provider == provider
                )
            ).first()
            
            if oauth_account:
                # Actualizar tokens existentes
                oauth_account.access_token = access_token
                oauth_account.refresh_token = refresh_token
                oauth_account.expires_at = expires_at
            else:
                # Crear nueva cuenta OAuth
                oauth_account = OAuthAccount(
                    user_id=user.id,
                    provider=provider,
                    oauth_id=oauth_id,
                    access_token=access_token,
                    refresh_token=refresh_token,
                    expires_at=expires_at
                )
            
            session.add(oauth_account)
            session.commit()
            return oauth_account