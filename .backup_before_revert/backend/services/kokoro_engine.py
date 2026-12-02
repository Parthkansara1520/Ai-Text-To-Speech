"""
Kokoro TTS Engine Integration Module for AI TTS Studio.
Kokoro is an 82M open-weights TTS model known for incredible voice quality and efficiency.
This module provides a drop-in architecture for Kokoro TTS without modifying any frontend code.
"""
import os
import asyncio
from typing import List, Dict, Any, Tuple, Optional
from .base import BaseTTSEngine

KOKORO_VOICES = [
    {"id": "af_heart", "name": "Heart (Expressive & Natural)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    {"id": "af_bella", "name": "Bella (Warm & Warmhearted)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    {"id": "af_sarah", "name": "Sarah (Clear & Narrative)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    {"id": "am_adam", "name": "Adam (Deep & Confident)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
    {"id": "am_michael", "name": "Michael (Professional Voiceover)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
    {"id": "bf_emma", "name": "Emma (British RP)", "gender": "Female", "language": "en-GB", "language_name": "English (UK)"},
    {"id": "bm_george", "name": "George (Classic British)", "gender": "Male", "language": "en-GB", "language_name": "English (UK)"},
]


class KokoroTTSEngine(BaseTTSEngine):
    def __init__(self, models_dir: str = "models"):
        self.models_dir = os.path.abspath(models_dir)
        self.model_path = os.path.join(self.models_dir, "kokoro-v0_19.onnx")
        self.voices_path = os.path.join(self.models_dir, "voices.bin")

    @property
    def id(self) -> str:
        return "kokoro"

    @property
    def display_name(self) -> str:
        return "Kokoro TTS (Next-Gen 82M Neural Model)"

    @property
    def description(self) -> str:
        return "State-of-the-art 82M parameter lightweight open-weights TTS model."

    async def is_available(self) -> Tuple[bool, str]:
        # Check kokoro-onnx package
        try:
            import kokoro_onnx
        except ImportError:
            try:
                import kokoro
            except ImportError:
                return False, (
                    "Kokoro Python dependency not installed. "
                    "To enable, run: pip install kokoro-onnx soundfile"
                )

        # Check model weights
        if not os.path.exists(self.model_path):
            return False, (
                f"Kokoro model file missing at '{self.model_path}'. "
                "Download 'kokoro-v0_19.onnx' and 'voices.bin' into the backend/models directory."
            )

        return True, "Kokoro TTS model and runtime ready."

    async def get_voices(self, language: Optional[str] = None) -> List[Dict[str, Any]]:
        return KOKORO_VOICES

    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        available, reason = await self.is_available()
        if not available:
            raise RuntimeError(
                f"Kokoro TTS is not currently enabled: {reason}. "
                "Please select 'Edge Neural TTS' or install the Kokoro dependencies."
            )

        loop = asyncio.get_event_loop()

        def _synthesize_kokoro():
            import soundfile as sf
            from kokoro_onnx import Kokoro
            kokoro = Kokoro(self.model_path, self.voices_path)
            samples, sample_rate = kokoro.create(
                text,
                voice=voice_id or "af_heart",
                speed=speed,
                lang="en-us"
            )
            sf.write(output_path, samples, sample_rate)
            return sample_rate

        sample_rate = await loop.run_in_executor(None, _synthesize_kokoro)

        if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
            raise RuntimeError("Kokoro audio synthesis failed to write file.")

        return {
            "format": "wav",
            "sample_rate": sample_rate,
            "file_size": os.path.getsize(output_path),
            "voice_used": voice_id,
            "speed": speed,
            "engine": "kokoro",
        }
