import reflex as rx
from datetime import datetime, timedelta
from typing import Optional
from .models import Session, User

class SessionManager(rx.State):
    session_token: str = rx.Cookie()
    
    def create_session(self, user: User) -> Session:
        with rx.session() as session:
            # Limpiar sesiones antiguas
            self.cleanup_expired_sessions(user.id)
            
            new_session = Session(
                user_id=user.id,
                session_token=secrets.token_urlsafe(32),
                expires_at=datetime.utcnow() + timedelta(days=7)
            )
            session.add(new_session)
            session.commit()
            return new_session
            
    def cleanup_expired_sessions(self, user_id: int):
        with rx.session() as session:
            expired = session.exec(
                Session.select().where(
                    Session.user_id == user_id,
                    Session.expires_at < datetime.utcnow()
                )
            ).all()
            for exp_session in expired:
                session.delete(exp_session)
            session.commit()