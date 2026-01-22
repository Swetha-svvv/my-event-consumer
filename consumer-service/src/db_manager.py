import psycopg2
import time

class DBManager:
    conn = None

    @staticmethod
    def connect():
        while True:
            try:
                DBManager.conn = psycopg2.connect(
                    host="db",
                    database="event_db",
                    user="user",
                    password="password"
                )
                print("✅ Connected to PostgreSQL")
                break
            except Exception as e:
                print("⏳ Waiting for DB...", e)
                time.sleep(3)

    @staticmethod
    def insert_user(user_id, email):
        cur = DBManager.conn.cursor()
        cur.execute(
            "INSERT INTO users (id, email) VALUES (%s, %s) ON CONFLICT DO NOTHING",
            (user_id, email)
        )
        DBManager.conn.commit()

    @staticmethod
    def insert_order(order_id, user_id, amount):
        cur = DBManager.conn.cursor()
        cur.execute(
            "INSERT INTO orders (id, user_id, amount) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
            (order_id, user_id, amount)
        )
        DBManager.conn.commit()
