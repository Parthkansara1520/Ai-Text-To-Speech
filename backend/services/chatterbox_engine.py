"""
Chatterbox TTS Local Neural Engine implementation for AI TTS Studio.
Provides high-fidelity, expressive local speech synthesis with the voice 'DIVINE'.
Uses lazy imports to ensure the application starts smoothly even before dependencies are installed.
Directs all model weights and Hugging Face caches to Drive D: to protect Drive C:.
"""
import os
import sys
import asyncio
from pathlib import Path
from typing import List, Dict, Any, Tuple
from .base import BaseTTSEngine


class ChatterboxTTSEngine(BaseTTSEngine):
    def __init__(self, models_dir: str = None):
        if models_dir is None:
            # Default to backend/models directory on the project drive (Drive D:)
            base_backend = Path(__file__).resolve().parent.parent
            self.models_dir = str(base_backend / "models")
        else:
            self.models_dir = os.path.abspath(models_dir)

        # Ensure directory exists on Drive D:
        os.makedirs(self.models_dir, exist_ok=True)

        # Cache paths located on Drive D: to preserve Drive C: space
        self.hf_cache_dir = os.path.join(self.models_dir, "hf_cache")
        self.torch_cache_dir = os.path.join(self.models_dir, "torch_cache")
        os.makedirs(self.hf_cache_dir, exist_ok=True)
        os.makedirs(self.torch_cache_dir, exist_ok=True)

        # Redirect Hugging Face and PyTorch caches to Drive D:
        os.environ.setdefault("HF_HOME", self.hf_cache_dir)
        os.environ.setdefault("TORCH_HOME", self.torch_cache_dir)

        self._model = None
        self._device = None

    @property
    def id(self) -> str:
        return "chatterbox"

    @property
    def display_name(self) -> str:
        return "Chatterbox TTS (Local Neural Engine)"

    @property
    def description(self) -> str:
        return "Free open-source neural TTS running 100% locally with expressive voice DIVINE."

    async def is_available(self) -> Tuple[bool, str]:
        """
        Check whether PyTorch and Chatterbox TTS packages are installed and ready.
        Safe lazy check using importlib that never blocks or crashes if packages are missing.
        """
        import importlib.util

        # 1. Check PyTorch
        if importlib.util.find_spec("torch") is None:
            return False, (
                "PyTorch is not installed. To enable DIVINE, install torch: "
                "pip install torch torchaudio"
            )

        # 2. Check chatterbox package
        if importlib.util.find_spec("chatterbox") is None:
            return False, (
                "Chatterbox package is not installed. To enable DIVINE, install: "
                "pip install chatterbox-tts"
            )

        # 3. Check device capability (CUDA GPU or CPU fallback)
        try:
            import torch
            device_msg = "GPU (CUDA)" if torch.cuda.is_available() else "CPU (Multi-threaded)"
        except Exception:
            device_msg = "CPU (Multi-threaded)"

        return True, f"Chatterbox engine is ready for local synthesis on {device_msg}."

    async def get_voices(self) -> List[Dict[str, Any]]:
        """
        Return the supported voices for Chatterbox.
        The user-facing voice display name must remain strictly 'DIVINE'.
        """
        return [
            {
                "id": "divine",
                "name": "DIVINE",
                "gender": "Neutral",
                "language": "en-US",
                "language_name": "English (US)",
            }
        ]

    def _get_device(self) -> str:
        try:
            import torch
            return "cuda" if torch.cuda.is_available() else "cpu"
        except Exception:
            return "cpu"

    def _load_model_sync(self):
        """Synchronously load model weights using Drive D: cache."""
        if self._model is not None:
            return self._model

        # Ensure environment variables point to Drive D: cache
        os.environ["HF_HOME"] = self.hf_cache_dir
        os.environ["TORCH_HOME"] = self.torch_cache_dir

        from chatterbox.tts import ChatterboxTTS
        self._device = self._get_device()
        self._model = ChatterboxTTS.from_pretrained(device=self._device)
        return self._model

    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        """
        Synthesize speech from text using local Chatterbox TTS.
        Runs inference in an executor to keep FastAPI asynchronous and responsive.
        """
        available, reason = await self.is_available()
        if not available:
            raise RuntimeError(
                f"Selected engine '{self.display_name}' is not ready: {reason} "
                "Please install dependencies in Phase 3 or select 'Edge Neural TTS' in the meantime."
            )

        loop = asyncio.get_event_loop()

        def _synthesize():
            import torchaudio as ta
            model = self._load_model_sync()

            # Ensure parent output directory exists
            os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

            # Check if optional reference sample exists for custom timbre
            ref_path = os.path.join(self.models_dir, "divine_reference.wav")
            audio_prompt = ref_path if os.path.exists(ref_path) else None

            # Generate audio waveform
            wav = model.generate(text, audio_prompt_path=audio_prompt)

            # Save as WAV file
            ta.save(output_path, wav, model.sr)
            return getattr(model, "sr", 24000)

        sample_rate = await loop.run_in_executor(None, _synthesize)

        if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
            raise RuntimeError("Chatterbox audio synthesis failed: output file is missing or empty.")

        return {
            "format": "wav",
            "sample_rate": sample_rate,
            "file_size": os.path.getsize(output_path),
            "voice_used": "DIVINE",
            "speed": speed,
            "engine": "chatterbox",
            "note": "Local neural speech generated offline via Chatterbox.",
        }
