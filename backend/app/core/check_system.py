import os
from dotenv import load_dotenv
from sqlalchemy import create_engine


load_dotenv()

db_url = os.getenv("DATABASE_URL")
api_key = os.getenv("OPENAI_API_KEY")

print(f"--- Kontrol Paneli ---")
print(f"Veritabanı URL: {db_url}")
print(f"OpenAI Key: {'Mevcut ✅' if api_key else 'Eksik ❌'}")

try:
    engine = create_engine(db_url)
    connection = engine.connect()
    print("Veritabanı Bağlantısı: Başarılı ✅")
    connection.close()
except Exception as e:
    print(f"Veritabanı Bağlantısı: Hata ❌ -> {e}")


    