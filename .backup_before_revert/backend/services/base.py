"""
Base TTS Engine Interface for AI TTS Studio.
Defines the contract that all speech synthesis engines must implement.
This allows seamless switching between Edge TTS, Windows SAPI5, and Kokoro TTS.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple, Optional


class BaseTTSEngine(ABC):
    @property
    @abstractmethod
    def id(self) -> str:
        """Unique identifier for this TTS engine (e.g. 'edge', 'sapi', 'kokoro')."""
        pass

    @property
    @abstractmethod
    def display_name(self) -> str:
        """Human-readable name for display in the UI."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Brief description of the engine capabilities."""
        pass

    @abstractmethod
    async def is_available(self) -> Tuple[bool, str]:
        """
        Check whether this engine is currently installed, configured, and ready to use.
        Returns:
            (available: bool, reason_or_status: str)
        """
        pass

    @abstractmethod
    async def get_voices(self, language: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Retrieve available voices for this engine, optionally filtered by language mode.
        Returns:
            List of voice dicts with keys:
            id: str
            name: str
            gender: 'Female' | 'Male' | 'Neutral'
            language: str (e.g. 'en-US', 'gu-IN', 'hi-IN')
            language_name: str (e.g. 'English (US)', 'Gujarati', 'Hindi')
            accent_or_style: str optional
        """
        pass

    @abstractmethod
    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        """
        Synthesize speech from text and save to output_path.
        Args:
            text: Input text to synthesize.
            voice_id: ID of the voice to use.
            speed: Speed multiplier (e.g. 1.0 for normal, 0.75 for slower, 1.25 for faster).
            output_path: Target filesystem path to save audio (mp3 or wav).
        Returns:
            Dict containing metadata: duration_seconds, format, file_size_bytes, etc.
        """
        pass
