import psycopg2

def connect():
    return psycopg2.connect(
        dbname="email_system",
        user="postgres",
        password="ram",  # replace with your DB password
        host="localhost",
        port="5432"
    )

def create_table():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS email_logs (
            id SERIAL PRIMARY KEY,
            recipient VARCHAR(255),
            subject VARCHAR(255),
            status VARCHAR(50),
            send_time TIMESTAMP,
            latency FLOAT
        );
    """)
    conn.commit()
    conn.close()
    print("✅ Table created successfully.")

def log_email(recipient, subject, status, send_time, latency):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO email_logs (recipient, subject, status, send_time, latency)
        VALUES (%s, %s, %s, %s, %s)
    """, (recipient, subject, status, send_time, latency))
    conn.commit()
    conn.close()
