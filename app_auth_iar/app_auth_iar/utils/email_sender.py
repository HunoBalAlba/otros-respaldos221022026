# # utils/email_sender.py
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# import os
# from dotenv import load_dotenv

# load_dotenv()

# class EmailSender:
#     def __init__(self):
#         self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
#         self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
#         self.sender_email = os.getenv('SMTP_EMAIL')
#         self.password = os.getenv('SMTP_PASSWORD')

#     async def send_reset_email(self, to_email: str, token: str) -> bool:
#         try:
#             message = MIMEMultipart()
#             message["From"] = self.sender_email
#             message["To"] = to_email
#             message["Subject"] = "Recuperación de Contraseña"

#             body = f"""
#             Has solicitado recuperar tu contraseña.
            
#             Tu token de recuperación es: {token}
            
#             Este token expirará en 30 minutos.
            
#             Si no solicitaste este cambio, ignora este mensaje.
#             """
            
#             message.attach(MIMEText(body, "plain"))

#             with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
#                 server.starttls()
#                 server.login(self.sender_email, self.password)
#                 server.sendmail(self.sender_email,to_email,message.as_string())
#                 server.quit()
#                 print("correo enviado exitosamente.")
#                 #server.send_message(message)
            
#             return True
#         except Exception as e:
#             print(f"Error sending email: {str(e)}")
#             return False
