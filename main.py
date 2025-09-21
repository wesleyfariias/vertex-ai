import os
import uvicorn
from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AGENTS_DIR = os.path.join(BASE_DIR, "apps")  # <- pasta que contém as subpastas de agents

app: FastAPI = get_fast_api_app(
    agents_dir=AGENTS_DIR,
    session_service_uri="sqlite:///./sessions.db",
    allow_origins=["*"],
    web=True,  # habilita a UI web do ADK
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
