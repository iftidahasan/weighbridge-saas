"""FastAPI application entry point."""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import get_settings
from app.core.database import init_db, get_db
from app.core.security import decode_token
from app.models import tenant as tenant_models
from app.models import user as user_models
from app.models import party as party_models
from app.models import item as item_models
from app.models import vehicle as vehicle_models
from app.models import weighing as weighing_models
from app.models import ticket as ticket_models
from app.models import stock as stock_models

from app.routers import tenants, auth, parties, items, vehicles, weighings, tickets, stock, billing

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup() -> None:
    await init_db()


# Include routers
app.include_router(tenants.router, prefix="/tenants", tags=["tenants"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(parties.router, prefix="/parties", tags=["parties"])
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(vehicles.router, prefix="/vehicles", tags=["vehicles"])
app.include_router(weighings.router, prefix="/weighings", tags=["weighings"])
app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
app.include_router(stock.router, prefix="/stock", tags=["stock"])
app.include_router(billing.router, prefix="/billing", tags=["billing"])


@app.get("/health")
async def health():
    return {"status": "ok", "app": settings.APP_NAME, "version": settings.APP_VERSION}


@app.get("/")
async def root():
    return {
        "message": "Weighbridge + ERP SaaS — Bangladesh",
        "tiers": {
            "starter": settings.TIER_STARTER_PRICE,
            "growth": settings.TIER_GROWTH_PRICE,
            "enterprise": settings.TIER_ENTERPRISE_PRICE,
        },
        "currency": "BDT",
    }