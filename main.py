from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
import models
from datetime import datetime

# Création des tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dépendance pour la DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ➡️ API pour enregistrer une partie
@app.post("/games/")
def create_game(player: str, duration_seconds: int, db: Session = Depends(get_db)):
    game = models.Game(player=player, duration_seconds=duration_seconds)
    db.add(game)
    db.commit()
    db.refresh(game)
    return game

# ➡️ API pour récupérer l'historique
@app.get("/games/")
def read_games(db: Session = Depends(get_db)):
    games = db.query(models.Game).order_by(models.Game.created_at.desc()).all()
    return [
        {
            "id": g.id,
            "player": g.player,
            "duration": f"{g.duration_seconds // 60:02}:{g.duration_seconds % 60:02}",
            "created_at": g.created_at
        }
        for g in games
    ]

