from modules.email_sender import send_email
from modules.monitor import monitor_emails
from modules.manager import create_table

import schedule
import time

# Ensure DB table exists
create_table()

# Sender credentials
SENDER_EMAIL = "sairamma9893@gmail.com"
SENDER_PASS = "rqwl wmut jgrt zxzj"  # Gmail App Password

# Send a test email
send_email(
    recipient="17551a0456@gmail.com",
    subject="Test Email",
    message="This is a test email from Python project.",
    sender_email=SENDER_EMAIL,
    sender_pass=SENDER_PASS
)

# Schedule monitoring every 30 minutes
schedule.every(30).minutes.do(lambda: monitor_emails())

# Keep the script running
while True:
    schedule.run_pending()
    time.sleep(1)
