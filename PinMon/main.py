from fastapi import FastAPI

app = FastAPI(
    title="Pincode Alot API",
    description="Auto track the city & state just from pincode"
)

@app.get("/")
def root():
    return{"message": "Pincode Alot API"}








