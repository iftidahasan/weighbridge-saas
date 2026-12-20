# Deploy — Weighbridge ERP SaaS

## Prerequisites
- Docker + docker-compose
- A domain (optional; canonical/hreflang intentionally absent until owner supplies production domain)

## Local dev (SQLite, offline-first)
```bash
cp .env.example .env
docker-compose up --build
# API: http://localhost:8000/docs
# Frontend: http://localhost:80
```

## Production (PostgreSQL)
Change `DATABASE_URL` in `.env` to a PostgreSQL connection string, then:
```bash
docker-compose up -d
```

## Migrations
Alembic is configured. Run:
```bash
docker-compose exec api alembic upgrade head
```

## Bangladesh ops notes
- Billing in BDT (999 / 1,999 / 3,999 monthly).
- Collect via bKash / Nagad / bank; suspend after 15 days overdue.
- Trade license + VAT (BIN) required before billing businesses.
- Hardware (indicator, PC, printer, load cell, calibration) sold separately upfront.
- Offline-first: rural power/internet is unreliable — local DB syncs when online.