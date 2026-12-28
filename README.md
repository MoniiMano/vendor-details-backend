# Vendor platform (API)

FastAPI + SQLAlchemy + PostgreSQL backend for vendor CRUD.

See the full stack write-up in the frontend repo: **`../vendor-frontend/ARCHITECTURE.md`**.

## Endpoints

| Method | Path | Summary |
|--------|------|---------|
| POST | `/vendors/` | Create vendor |
| GET | `/vendors/` | List vendors |
| GET | `/vendors/{vendor_id}` | Get vendor |
| PUT | `/vendors/{vendor_id}` | Update vendor |
| DELETE | `/vendors/{vendor_id}` | Delete vendor |

## Run

```bash
cd vendor_platform
.\venv\Scripts\activate
python -m uvicorn app.main:app --reload
```

Open http://localhost:8000/docs for interactive API docs.