from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .database import get_db, Base, engine
from .schemas import SearchRequest, LeadResponse
from .scraper import scrape_instagram, scrape_tiktok

app = FastAPI(title="Leads Scraper API", description="API para scraping de leads em Instagram e TikTok")

# Crie tabelas se não existirem
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health(db: Session = Depends(get_db)):
    return {"status": "ok", "db_connected": True}

@app.post("/search", response_model=List[LeadResponse])
def search_leads(request: SearchRequest, db: Session = Depends(get_db)):
    if request.platform == "instagram":
        leads = scrape_instagram(request.keyword, request.from_date, db)
    elif request.platform == "tiktok":
        leads = scrape_tiktok(request.keyword, request.from_date, db)
    else:
        raise HTTPException(status_code=400, detail="Plataforma inválida")
    
    return leads