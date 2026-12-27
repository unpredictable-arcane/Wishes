from fastapi import FastAPI
from database import create_tables
from contextlib import asynccontextmanager

from routes.orders import router as orders_router
from routes.stats import router as stats_router

@asynccontextmanager 
async def  lifespan(app: FastAPI):
    create_tables()
    print("Database tables created..")
    yield 
    print("Application shutdown..")

app = FastAPI(
    title="Nidorino fast Delivery API",
    description="API for managing fast medicine deliveries and track it's status every minute..",
    version="2.3.2",
    lifespan=lifespan
)

app.include_router(orders_router)
app.include_router(stats_router)

app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}

