from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import db
from .routers import health, orders


@asynccontextmanager
async def lifespan(_app: FastAPI):
    db.init_db()
    yield


app = FastAPI(title="orders", lifespan=lifespan)
app.include_router(orders.router, prefix="/api")
app.include_router(health.router)
