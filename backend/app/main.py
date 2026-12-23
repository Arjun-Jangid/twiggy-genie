from fastapi import FastAPI
from backend.app.database import engine, Base


app = FastAPI(
    title="Twiggy Genie API",
    description="AI-powered food ordering backend",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():

    return {
        "message": "Welcome to Twiggy Genie API",
        "status": "running"
    }

