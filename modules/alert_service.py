import smtplib
from email.mime.text import MIMEText

def send_alert(message):
    sender = "monitor@system.com"
    recipient = "admin@system.com"
    msg = MIMEText(message)
    msg['Subject'] = "Email System Alert"
    msg['From'] = sender
    msg['To'] = recipient

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender, "your_app_password")  # replace with real password
            server.sendmail(sender, recipient, msg.as_string())
        print("✅ Alert sent to admin.")
    except Exception as e:
        print(f"❌ Failed to send alert: {e}")
