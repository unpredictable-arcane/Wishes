from fastapi import FastAPI 
from contextlib import asynccontextmanager
from database import create_tables
from routes.reviews import router as reviews_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Lifespan starts here")
    create_tables()
    print("Database tables created")
    yield
    #shutdown- cleanup here
    print("Shutting down the app")

app = FastAPI(
    title="Arcanine Reviews API",
    description="Reviews API for Pokémon based threatre",
    lifespan=lifespan
)

app.include_router(reviews_router)
# now anything which starts with /reviews will automatically handled by this routing configuration

@app.get("/")
def root():
    return {"message": "Welcome to the arcanine review API"}

