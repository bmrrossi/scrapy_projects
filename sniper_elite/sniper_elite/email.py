import os
import smtplib
from email.mime.text import MIMEText


def send_email(subject, body):
    smtp_server = os.getenv('EMAIL_SETTINGS')['smtp.server']
    port = os.getenv('EMAIL_SETTINGS')['port']
    user = os.getenv('EMAIL_SETTINGS')['user']
    password = os.getenv('EMAIL_SETTINGS')['password']

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = user
    msg['To'] = os.getenv('EMAIL_TO')

    try:
        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()
            server.login(user, password)
            server.sendmail(user, msg['To'], msg.as_string())
        print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")