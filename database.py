from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# PostgreSQL ulanish manzili (O'zingizning parolingiz va baza nomingizni yozasiz)
# Format: postgresql://foydalanuvchi:parol@localhost:5432/baza_nomi
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:19751977@localhost:5432/akfaprodub"

# Engine yaratish
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Sessiya fabrikasi
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Bazaviy model klassi
Base = declarative_base()