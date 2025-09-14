from datetime import datetime
import time
from instagrapi import Client as InstagrapiClient
from TikTokApi import TikTokApi
from transformers import pipeline
from sqlalchemy.orm import Session
from .models import Lead
from dotenv import load_dotenv
import os

load_dotenv()

# Inicialize NLP (use modelo em PT para melhor precisão)
classifier = pipeline("sentiment-analysis", model="neuralmind/bert-base-portuguese-cased")

def analyze_interest(comment: str) -> float:
    """
    Analisa o interesse no comentário.
    Retorna score de 0 a 1, onde alto indica interesse positivo.
    """
    if not comment:
        return 0.0
    result = classifier(comment)[0]
    # Ajuste: assuma 'POSITIVE' como interesse
    return result['score'] if result['label'] == 'POSITIVE' else 0.0

def scrape_instagram(keyword: str, from_date: datetime = None, db: Session = None) -> list:
    """
    Scraping para Instagram.
    """
    client = InstagrapiClient()
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    if username and password:
        client.login(username, password)
    
    hashtag = keyword.lstrip('#')
    medias = client.hashtag_medias_recent(hashtag, amount=10)  # Limite para testes, aumente com cuidado
    
    results = []
    for media in medias:
        if from_date and media.taken_at < from_date:
            continue
        comments = client.media_comments(media.pk, amount=20)
        for comment in comments:
            score = analyze_interest(comment.text)
            if score > 0.7:  # Threshold ajustável
                lead = Lead(
                    platform="instagram",
                    post_url=f"https://www.instagram.com/p/{media.code}/",
                    keyword=keyword,
                    post_date=media.taken_at,
                    user_name=comment.user.username,
                    comment=comment.text,
                    interest_level=score
                )
                db.add(lead)
                results.append(lead)
        time.sleep(2)  # Rate limiting para evitar ban
    db.commit()
    return results

def scrape_tiktok(keyword: str, from_date: datetime = None, db: Session = None) -> list:
    """
    Scraping para TikTok.
    """
    api = TikTokApi.get_instance()  # Pode precisar de verifyFp ou custom device_id para produção
    videos = api.search.videos(keyword, count=10)
    
    results = []
    for video in videos:
        video_time = datetime.fromtimestamp(video.create_time)
        if from_date and video_time < from_date:
            continue
        comments = video.comments(count=20)
        for comment in comments:
            score = analyze_interest(comment.text)
            if score > 0.7:
                lead = Lead(
                    platform="tiktok",
                    post_url=video.share_url,
                    keyword=keyword,
                    post_date=video_time,
                    user_name=comment.author.unique_id,
                    comment=comment.text,
                    interest_level=score
                )
                db.add(lead)
                results.append(lead)
        time.sleep(2)  # Rate limiting
    db.commit()
    return results