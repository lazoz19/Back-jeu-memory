from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL pour SQLite (fichier local)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# Création du moteur (connecteur à la base)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Session (interaction avec la base)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base pour définir les modèles
Base = declarative_base()
