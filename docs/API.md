# Weighbridge ERP — API Reference

Base URL: `http://localhost:8000`

## Auth
- `POST /auth/register` — create user (email, full_name, password, role)
- `POST /auth/login` — OAuth2 password flow, returns access_token
- `GET /auth/me` — current user (requires Bearer token)

## Tenants
- `POST /tenants/` — create tenant (name, subdomain, tier, monthly_price_bdt)
- `GET /tenants/` — list tenants
- `GET /tenants/{id}` — get tenant

## Parties (customers/suppliers)
- `POST /parties/`, `GET /parties/`, `GET /parties/{id}`, `PATCH /parties/{id}`
- Fields: name, name_bn (Bangla), phone, address, nid, opening_due_bdt

## Items (commodities)
- `POST /items/`, `GET /items/`, `GET /items/{id}`, `PATCH /items/{id}`
- Fields: name, name_bn, unit (kg/ton), rate_per_unit_bdt

## Vehicles
- `POST /vehicles/`, `GET /vehicles/`, `GET /vehicles/{id}`, `PATCH /vehicles/{id}`
- Fields: number, owner_name, tare_weight_kg

## Weighings (core transaction)
- `POST /weighings/` — party_id, vehicle_id, item_id, gross/tare/net weight_kg
- `GET /weighings/` — list
- `GET /weighings/{id}`, `PATCH /weighings/{id}`

## Tickets (printed receipts)
- `POST /tickets/`, `GET /tickets/`, `GET /tickets/{id}`
- Fields: weighing_id, party_id, vehicle_id, item_id, ticket_number, amounts

## Stock
- `GET /stock/` — stock ledger

## Billing
- `GET /billing/tiers` — starter/growth/enterprise limits and prices
- `GET /billing/me/tier` — current tenant tier

## Health
- `GET /health`

## Notes
- All mutating endpoints require Bearer auth except tenant creation and auth.
- Multi-tenancy: every record carries tenant_id; queries are filtered by the current user's tenant.
- Offline: frontend caches reads and queues writes; syncs when `navigator.onLine` returns true.