# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="TaskMate API")

# Development CORS (allow all). Tighten this in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # <-- change to your front-end origin in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ping")
async def ping():
    return {"message": "pong"}
