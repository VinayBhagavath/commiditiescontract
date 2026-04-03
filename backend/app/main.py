import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from app.config import get_settings
from app.database import init_db
from app.routers import contracts, demo, taxonomy

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    Path(settings.file_storage_path).mkdir(parents=True, exist_ok=True)
    init_db()
    logger.info("ClauseGuard API ready (HF model: %s)", settings.hf_model_id)
    yield


app = FastAPI(title="ClauseGuard API", lifespan=lifespan)

settings = get_settings()
origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(contracts.router)
app.include_router(demo.router)
app.include_router(taxonomy.router)


@app.get("/", response_class=HTMLResponse)
def root():
    """Avoid 404 when someone opens the API port in a browser by mistake."""
    return """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"/><title>ClauseGuard API</title></head>
<body style="font-family:system-ui;max-width:40rem;margin:2rem auto;padding:0 1rem">
  <h1>ClauseGuard API</h1>
  <p>This URL is the <strong>backend</strong> only. The website runs on the Next.js dev server.</p>
  <p>Open the app: <a href="http://localhost:3000">http://localhost:3000</a></p>
  <p><a href="/docs">OpenAPI docs</a> · <a href="/health">/health</a></p>
</body>
</html>"""


@app.get("/health")
def health():
    return {"status": "ok"}
