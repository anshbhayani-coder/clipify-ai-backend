
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CLIPIFY AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "app": "CLIPIFY AI",
        "status": "Backend online!"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
