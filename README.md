# Weighbridge + ERP SaaS — Bangladesh

A production-grade, offline-first weighbridge weighing + ERP system sold as monthly SaaS (৳999 / ৳1,999 / ৳3,999 BDT) for weighbridge owners in Bangladesh.

## Stack
- **Backend:** Python 3.11, FastAPI, SQLAlchemy 2.0 (async), SQLite/PostgreSQL, Alembic
- **Frontend:** Vanilla HTML/CSS/JS, no build step, no CDN, self-hosted
- **Deploy:** Docker + docker-compose

## Structure
```
backend/            FastAPI application
  app/
    core/           config, database, security
    models/         SQLAlchemy models (tenant, user, party, item, vehicle, weighing, ticket, stock)
    schemas/        Pydantic request/response schemas
    routers/        REST API routers
    services/       sync, ticket, billing logic
frontend/           Single-page offline-first UI (Bangla/EN)
docs/               API, deploy, pricing
```

## Quick start
```bash
cp .env.example .env
docker-compose up --build
# API docs: http://localhost:8000/docs
# Frontend: http://localhost:80
```

## Tiers
See `docs/PRICING.md`.

## Bangladesh specifics
- Bangla UI for weighbridge operators; English for reports.
- Offline-first: local DB syncs when connection returns (rural power/internet unreliable).
- Monthly billing in BDT via bKash / Nagad / bank.
- Trade license + VAT (BIN) required before billing businesses.
- Hardware sold separately upfront; SaaS fee is monthly only.

## Roadmap (90 days)
1. Weeks 1–2: research & validation (indicators, pilot visits, billing setup)
2. Weeks 3–6: MVP build (this repo)
3. Weeks 5–6: legal & ops (trade license, VAT, bank, bKash/Nagad)
4. Weeks 7–10: pilot on 3 scales in one district
5. Weeks 11–12: launch at 999/1,999/3,999 BDT; target 5 paying customers
6. Months 4–6: scale to 10+ customers, second district, field engineer

## Non-negotiables
- No framework/Tailwind/bundler/CDN on the frontend.
- English and Bangla share the same DOM contract; translate only visible copy.
- No unverified claims (no invented clients, metrics, or uptime).
- Offline-first by design.