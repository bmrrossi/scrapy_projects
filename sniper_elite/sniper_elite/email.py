import os
import smtplib
from email.mime.text import MIMEText
from sniper_elite.settings import EMAIL_SETTINGS, EMAIL_TO


def send_email(subject, body):
    smtp_server = EMAIL_SETTINGS['smtp.server']
    port = EMAIL_SETTINGS['port']
    user = EMAIL_SETTINGS['user']
    password = EMAIL_SETTINGS['password']

    print(port, user)

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = user
    msg['To'] = EMAIL_TO

    try:
        with smtplib.SMTP_SSL(smtp_server, port) as server:            
            server.login(user, password)
            server.sendmail(user, msg['To'], msg.as_string())
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False