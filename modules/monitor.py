import psycopg2
from modules.alert_service import send_alert

def monitor_emails():
    conn = psycopg2.connect(
        dbname="email_system",
        user="postgres",
        password="ram",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM email_logs")
    total = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM email_logs WHERE status='Failed'")
    failed = cur.fetchone()[0]

    if total > 0:
        success_rate = ((total - failed) / total) * 100
        print(f"Current success rate: {success_rate:.2f}%")
        if success_rate < 95:
            send_alert(f"Alert: Success rate dropped to {success_rate:.2f}%")

    conn.close()
