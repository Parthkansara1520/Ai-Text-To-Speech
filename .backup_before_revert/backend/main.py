"""
AI TTS Studio - FastAPI Backend Application.
Provides REST APIs for voice selection, engine discovery, and audio generation.
"""
import os
import sys
import uuid
import time
import asyncio
from pathlib import Path

# Use SelectorEventLoop on Windows for robust compatibility
if sys.platform == "win32":
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    except Exception:
        pass
from typing import Optional
from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .config import HOST, PORT, OUTPUT_FOLDER, CORS_ORIGINS, DEFAULT_ENGINE, BACKEND_DIR
from .services.engine_manager import TTSEngineManager, LANGUAGE_MODES_CONFIG

app = FastAPI(
    title="AI TTS Studio API",
    description="High-performance Text-to-Speech synthesis service supporting Edge Neural TTS, Windows SAPI5, and Kokoro TTS with dedicated English, Gujarati, and Hindi pronunciation modes.",
    version="1.1.0"
)

# CORS middleware for React / Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS if CORS_ORIGINS != ["*"] else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = TTSEngineManager(default_engine_id=DEFAULT_ENGINE)


class SynthesisRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="The text content to convert to speech.")
    voice_id: Optional[str] = Field(None, description="Voice identifier (e.g. 'en-US-AriaNeural', 'gu-IN-DhwaniNeural', 'hi-IN-SwaraNeural').")
    speed: Optional[float] = Field(1.0, ge=0.25, le=3.0, description="Speech playback speed multiplier (0.5x - 2.0x).")
    engine: Optional[str] = Field(None, description="Engine identifier: 'edge', 'sapi', 'kokoro', or 'diagnostic'.")
    language: Optional[str] = Field("en", description="Language mode: 'en' (English), 'gu' (Gujarati), 'hi' (Hindi).")


@app.get("/api/status")
async def get_system_status():
    """Return backend status, configuration, supported TTS engines, and language modes."""
    engines_status = await manager.get_engines_status()
    return {
        "status": "online",
        "app_name": "AI TTS Studio",
        "version": "1.1.0",
        "default_engine": manager.default_engine_id,
        "language_modes": LANGUAGE_MODES_CONFIG,
        "engines": engines_status,
        "audio_storage_path": str(OUTPUT_FOLDER),
    }


@app.get("/api/voices")
async def list_voices(
    engine: Optional[str] = Query(None, description="Filter voices by engine ID"),
    language: Optional[str] = Query(None, description="Filter voices by language: 'en', 'gu', or 'hi'")
):
    """List available voices for a given engine or language mode."""
    try:
        voices = await manager.get_all_voices(engine_id=engine, language=language)
        return {
            "engine": engine or manager.default_engine_id,
            "language": language or "all",
            "total_voices": len(voices),
            "voices": voices,
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to load voices: {str(e)}"
        )


@app.post("/api/generate")
async def generate_speech(payload: SynthesisRequest):
    """
    Synthesize speech from user text.
    Preserves native Unicode text for English, Gujarati, and Hindi.
    Dispatches to selected voice and returns direct playable audio URL.
    """
    clean_text = payload.text.strip()
    if not clean_text:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Text cannot be empty or only whitespace."
        )

    # Determine default voice per language if voice_id not provided
    chosen_voice = payload.voice_id
    if not chosen_voice:
        lang_key = (payload.language or "en").lower()
        if lang_key in ("gu", "gujarati"):
            chosen_voice = "gu-IN-DhwaniNeural"
        elif lang_key in ("hi", "hindi"):
            chosen_voice = "hi-IN-SwaraNeural"
        else:
            chosen_voice = "en-US-AriaNeural"

    # Determine file extension based on engine
    engine_id = payload.engine or manager.default_engine_id
    ext = "mp3" if engine_id == "edge" else "wav"
    unique_filename = f"tts_{int(time.time())}_{uuid.uuid4().hex[:8]}.{ext}"
    target_filepath = OUTPUT_FOLDER / unique_filename

    try:
        synth_result = await manager.synthesize(
            text=clean_text,
            voice_id=chosen_voice,
            speed=payload.speed or 1.0,
            engine_id=payload.engine,
            output_path=str(target_filepath),
            language=payload.language
        )
    except RuntimeError as r_err:
        # Expected domain errors (missing dependency, engine not ready)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(r_err)
        )
    except Exception as e:
        # Unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Speech synthesis error: {str(e)}"
        )

    return {
        "success": True,
        "audio_url": f"/api/audio/{unique_filename}",
        "filename": unique_filename,
        "format": synth_result.get("format", ext),
        "file_size": synth_result.get("file_size", 0),
        "engine": synth_result.get("engine", engine_id),
        "voice": chosen_voice,
        "language": payload.language or "en",
        "speed": payload.speed,
        "characters": len(clean_text),
        "note": synth_result.get("note", None),
    }


@app.get("/api/audio/{filename}")
async def get_audio_file(filename: str):
    """Serve synthesized audio files for direct in-browser playback and download."""
    # Prevent path traversal
    safe_name = os.path.basename(filename)
    file_path = OUTPUT_FOLDER / safe_name

    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Audio file '{safe_name}' not found."
        )

    media_type = "audio/mpeg" if safe_name.endswith(".mp3") else "audio/wav"
    return FileResponse(
        path=str(file_path),
        media_type=media_type,
        filename=safe_name,
        headers={
            "Accept-Ranges": "bytes",
            "Cache-Control": "public, max-age=3600"
        }
    )


# Mount static assets if built/available for immediate browser use
static_dir = BACKEND_DIR / "static"
if static_dir.exists():
    app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host=HOST, port=PORT, reload=True)
