import os
import psycopg2
from dotenv import load_dotenv

# .env faylini yuklash
load_dotenv()

# Bazaga ulanish
try:
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )
    print("Bazaga muvaffaqiyatli ulandik!")
    
    # Kursor yaratish
    cursor = conn.cursor()
    
    cursor.execute("SELECT version();")
    natija = cursor.fetchone()
    print("PostgreSQL versiyasi:", natija)
    
    # Ulanishni yopish
    cursor.close()
    conn.close()

except Exception as e:
    print("Xatolik yuz berdi:", e)



