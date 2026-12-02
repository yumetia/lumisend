from fastapi import FastAPI, Path
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.runner import run_curl, run_discord_user

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/run")
def run():
    return run_curl()


@app.get("/discord/users/{user_id}")
def discord_user(user_id: str = Path(pattern=r"^\d{1,20}$")):
    return run_discord_user(user_id)