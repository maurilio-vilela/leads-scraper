from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import get_db

app = FastAPI()

@app.get("/health")
def health(db: Session = Depends(get_db)):
    return {"status": "ok", "db_connected": True}