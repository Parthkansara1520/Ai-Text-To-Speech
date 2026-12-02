"""
TTS Engine Manager for AI TTS Studio.
Orchestrates multiple TTS engines: Edge Neural TTS, Windows SAPI, Kokoro, and Diagnostic.
Provides language-mode dispatching for English, Gujarati, and Hindi.
"""
from typing import Dict, List, Any, Optional
from .base import BaseTTSEngine
from .edge_engine import EdgeTTSEngine
from .sapi_engine import WindowsSAPIEngine
from .kokoro_engine import KokoroTTSEngine
from .diagnostic_engine import DiagnosticEngine

LANGUAGE_MODES_CONFIG = [
    {
        "id": "en",
        "name": "English",
        "native_name": "English",
        "flag": "🇬🇧 / 🇺🇸",
        "description": "Natural English intonation, word stress, and rhythm",
        "default_voice": "en-US-AriaNeural",
    },
    {
        "id": "gu",
        "name": "Gujarati",
        "native_name": "ગુજરાતી",
        "flag": "🇮🇳",
        "description": "Authentic Gujarati pronunciation using Dhwani & Niranjan",
        "default_voice": "gu-IN-DhwaniNeural",
    },
    {
        "id": "hi",
        "name": "Hindi",
        "native_name": "हिंदी",
        "flag": "🇮🇳",
        "description": "Natural Hindi Devanagari pronunciation using Swara & Madhur",
        "default_voice": "hi-IN-SwaraNeural",
    },
]


class TTSEngineManager:
    def __init__(self, default_engine_id: str = "edge"):
        self.engines: Dict[str, BaseTTSEngine] = {
            "edge": EdgeTTSEngine(),
            "sapi": WindowsSAPIEngine(),
            "kokoro": KokoroTTSEngine(),
            "diagnostic": DiagnosticEngine(),
        }
        self.default_engine_id = default_engine_id

    def get_engine(self, engine_id: Optional[str] = None) -> BaseTTSEngine:
        selected_id = engine_id or self.default_engine_id
        if selected_id not in self.engines:
            selected_id = "edge"
        return self.engines[selected_id]

    async def get_engines_status(self) -> List[Dict[str, Any]]:
        status_list = []
        for engine_id, engine in self.engines.items():
            available, reason = await engine.is_available()
            status_list.append({
                "id": engine.id,
                "display_name": engine.display_name,
                "description": engine.description,
                "available": available,
                "status_message": reason,
                "is_default": (engine.id == self.default_engine_id),
            })
        return status_list

    async def get_all_voices(
        self,
        engine_id: Optional[str] = None,
        language: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        engine = self.get_engine(engine_id)
        voices = await engine.get_voices(language=language)
        for v in voices:
            v["engine"] = engine.id
        return voices

    async def synthesize(
        self,
        text: str,
        voice_id: str,
        speed: float,
        engine_id: Optional[str],
        output_path: str,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        engine = self.get_engine(engine_id)

        # Check availability
        is_avail, reason = await engine.is_available()
        if not is_avail:
            raise RuntimeError(
                f"Selected engine '{engine.display_name}' is not ready: {reason}"
            )

        # If voice_id is missing but language is provided, choose default voice for that language
        final_voice = voice_id
        if not final_voice and language:
            lang_key = language.lower()
            if lang_key in ("gu", "gujarati"):
                final_voice = "gu-IN-DhwaniNeural"
            elif lang_key in ("hi", "hindi"):
                final_voice = "hi-IN-SwaraNeural"
            elif lang_key in ("en", "english"):
                final_voice = "en-US-AriaNeural"

        return await engine.generate_speech(
            text=text,
            voice_id=final_voice,
            speed=speed,
            output_path=output_path
        )


# Global singleton manager instance
engine_manager = TTSEngineManager()
