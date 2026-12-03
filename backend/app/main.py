
import logging

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.db.session import get_db


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title=settings.app_name,
    description="Finance Data and Document Operations Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/health/live", tags=["Health"])
def liveness_check():
    return {
        "status": "alive",
        "application": settings.app_name
    }


@app.get("/health/ready", tags=["Health"])
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

    except SQLAlchemyError as exc:
        logger.exception("Database readiness check failed")

        raise HTTPException(
            status_code=503,
            detail="Database is not ready"
        ) from exc

    return {
        "status": "ready",
        "dependencies": {
            "database": "connected"
        }
    }
