import smtplib
from email.mime.text import MIMEText
from datetime import datetime
from modules.manager import log_email

def send_email(recipient, subject, message, sender_email, sender_pass):
    start = datetime.now()
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_pass)
            server.sendmail(sender_email, recipient, msg.as_string())
        status = "Delivered"
    except Exception as e:
        status = "Failed"
    finally:
        end = datetime.now()
        latency = (end - start).total_seconds()
        log_email(recipient, subject, status, start, latency)
        print(f"Email to {recipient}: {status}")
