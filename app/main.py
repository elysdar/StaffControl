# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    engine = getattr(app.state, "engine", None)
    if engine is not None:
        await engine.dispose()
    redis_client = getattr(app.state, "redis", None)
    if redis_client is not None and hasattr(redis_client, "close"):
        await redis_client.close()


app = FastAPI(title="StaffControl API", lifespan=lifespan)
app.include_router(router)
