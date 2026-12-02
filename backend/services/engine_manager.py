"""
TTS Engine Manager for AI TTS Studio.
Orchestrates multiple TTS engines: Edge Neural TTS, Windows SAPI, Kokoro, and Diagnostic.
"""
from typing import Dict, List, Any, Optional
from .base import BaseTTSEngine
from .edge_engine import EdgeTTSEngine
from .chatterbox_engine import ChatterboxTTSEngine
from .sapi_engine import WindowsSAPIEngine
from .kokoro_engine import KokoroTTSEngine
from .diagnostic_engine import DiagnosticEngine


class TTSEngineManager:
    def __init__(self, default_engine_id: str = "edge"):
        self.engines: Dict[str, BaseTTSEngine] = {
            "edge": EdgeTTSEngine(),
            "chatterbox": ChatterboxTTSEngine(),
            "sapi": WindowsSAPIEngine(),
            "kokoro": KokoroTTSEngine(),
            "diagnostic": DiagnosticEngine(),
        }
        self.default_engine_id = default_engine_id

    def get_engine(self, engine_id: Optional[str] = None) -> BaseTTSEngine:
        selected_id = engine_id or self.default_engine_id
        if selected_id not in self.engines:
            # Fallback to edge or first available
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

    async def get_all_voices(self, engine_id: Optional[str] = None) -> List[Dict[str, Any]]:
        # If specific engine requested
        if engine_id and engine_id in self.engines:
            voices = await self.engines[engine_id].get_voices()
            for v in voices:
                v["engine"] = engine_id
            return voices

        # Default to Edge TTS voices, or SAPI, or Diagnostic
        primary = self.engines.get("edge")
        voices = await primary.get_voices()
        for v in voices:
            v["engine"] = "edge"
        return voices

    async def synthesize(
        self,
        text: str,
        voice_id: str,
        speed: float,
        engine_id: Optional[str],
        output_path: str
    ) -> Dict[str, Any]:
        engine = self.get_engine(engine_id)

        # Check availability
        is_avail, reason = await engine.is_available()
        if not is_avail:
            raise RuntimeError(
                f"Selected engine '{engine.display_name}' is not ready: {reason}"
            )

        return await engine.generate_speech(
            text=text,
            voice_id=voice_id,
            speed=speed,
            output_path=output_path
        )


# Global singleton manager instance
engine_manager = TTSEngineManager()
