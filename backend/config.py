"""
Configuration loader for AI TTS Studio.
Reads environment variables with fallback defaults.
"""
import os
import json
from pathlib import Path
from dotenv import load_dotenv

# Base backend directory
BACKEND_DIR = Path(__file__).resolve().parent

# Load .env file
load_dotenv(BACKEND_DIR / ".env")

HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
AUDIO_OUTPUT_DIR = os.getenv("AUDIO_OUTPUT_DIR", "audio_output")
DEFAULT_ENGINE = os.getenv("DEFAULT_ENGINE", "edge")

# Path to audio output folder
OUTPUT_FOLDER = BACKEND_DIR / AUDIO_OUTPUT_DIR
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# CORS origins
raw_cors = os.getenv("CORS_ORIGINS", '["*"]')
try:
    CORS_ORIGINS = json.loads(raw_cors)
except Exception:
    CORS_ORIGINS = ["*"]
