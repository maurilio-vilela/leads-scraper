# Lead Scraper para Instagram e TikTok

## Descrição
Sistema para vasculhar posts com hashtags/palavras-chave, analisar comentários para interesse e gerar leads.

## Arquitetura
- Backend: FastAPI + Python
- Frontend: React
- DB: PostgreSQL

## Instalação
- Backend: `pip install -r backend/requirements.txt`
- Frontend: `npm install`

## Deploy
- Use aaPanel para Nginx.
- PM2 para frontend: `pm2 start npm --name "frontend" -- run start`
