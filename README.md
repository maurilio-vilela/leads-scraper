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

# Leads Scraper

## Instalação Local
1. Clone repo.
2. Backend: cd backend; python -m venv venv; source venv/bin/activate; pip install -r requirements.txt.
3. Frontend: cd frontend; npm install; npm run dev.
4. Rode backend: bash run.sh.
5. Acesse frontend: http://localhost:5173 (Vite dev).

## Deploy VPS
1. Git pull no /www/wwwroot/leads-scraper.
2. Backend: Ative venv, instale deps, sudo systemctl start backend.
3. Frontend: npm run build; pm2 start ecosystem.config.js.
4. Configure NGINX no aaPanel com subdomínios.
5. Ative HTTPS via Let's Encrypt.

## Testes
- Backend: curl http://localhost:8010/health
- Frontend: Preencha form e verifique leads.

## Notas
- Ajuste thresholds e limites no scraper.py.
- Para produção, adicione proxies, autenticação JWT no FastAPI.
- Respeite termos de serviço das plataformas.