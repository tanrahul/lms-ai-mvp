from fastapi import FastAPI
from app.routers import health

app = FastAPI(title="LMS AI MVP")

app.include_router(health.router)

@app.get("/")
def root():
    return {"status": "ok", "message": "LMS AI MVP running"}
