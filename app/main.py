from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Smart Home API")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Smart Home API running"}