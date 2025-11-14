from prometheus_client import start_http_server, Gauge
import time
import psycopg2

# Define metrics
EMAILS_SENT = Gauge('emails_sent_total', 'Total emails sent')
EMAILS_SUCCESS = Gauge('emails_success_total', 'Total successfully delivered emails')
EMAILS_FAILED = Gauge('emails_failed_total', 'Total failed emails')


def collect_metrics():
    conn = psycopg2.connect(
        dbname="email_system",
        user="postgres",
        password="ram",
        host="localhost"
    )
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM email_logs;")
    total = cur.fetchone()[0]
    EMAILS_SENT.set(total)

    cur.execute("SELECT COUNT(*) FROM email_logs WHERE status='Delivered';")
    success = cur.fetchone()[0]
    EMAILS_SUCCESS.set(success)

    cur.execute("SELECT COUNT(*) FROM email_logs WHERE status='Failed';")
    failed = cur.fetchone()[0]
    EMAILS_FAILED.set(failed)

    conn.close()


if __name__ == "__main__":
    start_http_server(8000)  # Prometheus will scrape from this port
    while True:
        collect_metrics()
        time.sleep(30)
