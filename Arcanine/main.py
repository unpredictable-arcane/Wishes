from fastapi import FastAPI 
from contextlib import asynccontextmanager
from database import create_tables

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

@app.get("/")
def root():
    return {"message": "Welcome to the arcanine review API"}

