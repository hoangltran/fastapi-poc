from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import items_router
from app.db import Base, engine


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Ensure tables exist before serving traffic."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(items_router)


@app.get("/")
def read_root():
    return {"message": "Hello from uv + FastAPI!"}
