"""
Microsoft Edge Neural TTS Engine implementation.
Provides ultra-realistic, natural-sounding AI voices with zero local GPU/model weight download.
"""
import os
import asyncio
from typing import List, Dict, Any, Tuple
from .base import BaseTTSEngine
from .speech_enhancer import enhance_speech_text

# Curated high-quality voices representing major languages and styles
FALLBACK_VOICES = [
    # English (US)
    {"id": "en-US-AriaNeural", "name": "Aria (Natural & Expressive)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    {"id": "en-US-GuyNeural", "name": "Guy (Professional & Warm)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
    {"id": "en-US-JennyNeural", "name": "Jenny (Friendly & Conversational)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    {"id": "en-US-ChristopherNeural", "name": "Christopher (Authoritative)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
    {"id": "en-US-EricNeural", "name": "Eric (Casual & Upbeat)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
    {"id": "en-US-AnaNeural", "name": "Ana (Young & Gentle)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
    # English (UK)
    {"id": "en-GB-SoniaNeural", "name": "Sonia (Refined British)", "gender": "Female", "language": "en-GB", "language_name": "English (UK)"},
    {"id": "en-GB-RyanNeural", "name": "Ryan (Modern British)", "gender": "Male", "language": "en-GB", "language_name": "English (UK)"},
    # English (Australia)
    {"id": "en-AU-NatashaNeural", "name": "Natasha (Warm Australian)", "gender": "Female", "language": "en-AU", "language_name": "English (Australia)"},
    {"id": "en-AU-WilliamNeural", "name": "William (Australian Male)", "gender": "Male", "language": "en-AU", "language_name": "English (Australia)"},
    # English (India)
    {"id": "en-IN-NeerjaNeural", "name": "Neerja (Indian English)", "gender": "Female", "language": "en-IN", "language_name": "English (India)"},
    {"id": "en-IN-PrabhatNeural", "name": "Prabhat (Indian English)", "gender": "Male", "language": "en-IN", "language_name": "English (India)"},
    # Gujarati (India)
    {"id": "gu-IN-DhwaniNeural", "name": "Dhwani (Gujarati Female)", "gender": "Female", "language": "gu-IN", "language_name": "Gujarati (India)"},
    {"id": "gu-IN-NiranjanNeural", "name": "Niranjan (Gujarati Male)", "gender": "Male", "language": "gu-IN", "language_name": "Gujarati (India)"},
    # Hindi (India)
    {"id": "hi-IN-SwaraNeural", "name": "Swara (Hindi Female)", "gender": "Female", "language": "hi-IN", "language_name": "Hindi (India)"},
    {"id": "hi-IN-MadhurNeural", "name": "Madhur (Hindi Male)", "gender": "Male", "language": "hi-IN", "language_name": "Hindi (India)"},
    # Spanish
    {"id": "es-ES-ElviraNeural", "name": "Elvira (Castilian Spanish)", "gender": "Female", "language": "es-ES", "language_name": "Spanish (Spain)"},
    {"id": "es-ES-AlvaroNeural", "name": "Alvaro (Castilian Spanish)", "gender": "Male", "language": "es-ES", "language_name": "Spanish (Spain)"},
    {"id": "es-MX-DaliaNeural", "name": "Dalia (Mexican Spanish)", "gender": "Female", "language": "es-MX", "language_name": "Spanish (Mexico)"},
    # French
    {"id": "fr-FR-DeniseNeural", "name": "Denise (Standard French)", "gender": "Female", "language": "fr-FR", "language_name": "French (France)"},
    {"id": "fr-FR-HenriNeural", "name": "Henri (Standard French)", "gender": "Male", "language": "fr-FR", "language_name": "French (France)"},
    # German
    {"id": "de-DE-KatjaNeural", "name": "Katja (Standard German)", "gender": "Female", "language": "de-DE", "language_name": "German (Germany)"},
    {"id": "de-DE-ConradNeural", "name": "Conrad (Standard German)", "gender": "Male", "language": "de-DE", "language_name": "German (Germany)"},
    # Japanese
    {"id": "ja-JP-NanamiNeural", "name": "Nanami (Natural Japanese)", "gender": "Female", "language": "ja-JP", "language_name": "Japanese (Japan)"},
    {"id": "ja-JP-KeitaNeural", "name": "Keita (Natural Japanese)", "gender": "Male", "language": "ja-JP", "language_name": "Japanese (Japan)"},
]


class EdgeTTSEngine(BaseTTSEngine):
    @property
    def id(self) -> str:
        return "edge"

    @property
    def display_name(self) -> str:
        return "Edge Neural TTS (High Definition)"

    @property
    def description(self) -> str:
        return "Studio-grade neural speech synthesis with over 40 natural voices across 10+ languages."

    async def is_available(self) -> Tuple[bool, str]:
        try:
            import edge_tts
            return True, "Edge TTS library is installed and ready."
        except ImportError:
            return False, "edge-tts is not installed. Run 'pip install edge-tts' in your command prompt."

    async def get_voices(self) -> List[Dict[str, Any]]:
        try:
            import edge_tts
            raw_voices = await edge_tts.list_voices()
            voices = []
            for v in raw_voices:
                voices.append({
                    "id": v.get("ShortName", ""),
                    "name": f"{v.get('FriendlyName', v.get('ShortName', 'Voice')).split('-')[0].strip()} ({v.get('Gender', 'Voice')})",
                    "gender": v.get("Gender", "Neutral"),
                    "language": v.get("Locale", "en-US"),
                    "language_name": v.get("LocaleName", v.get("Locale", "en-US")),
                })
            return voices if voices else FALLBACK_VOICES
        except Exception:
            # Return curated high quality fallback voices
            return FALLBACK_VOICES

    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        try:
            import edge_tts
        except ImportError:
            raise RuntimeError(
                "edge-tts is not installed on this system. "
                "Please run: pip install edge-tts"
            )

        # Convert numeric speed (0.5 to 2.0) into Edge TTS rate percentage string (e.g. +20% or -15%)
        # speed = 1.0 => +0%
        # speed = 1.25 => +25%
        # speed = 0.8 => -20%
        rate_diff = int(round((speed - 1.0) * 100))
        rate_str = f"+{rate_diff}%" if rate_diff >= 0 else f"{rate_diff}%"

        # Ensure voice exists or fallback to Aria
        selected_voice = voice_id or "en-US-AriaNeural"

        cadence_text = enhance_speech_text(text)
        communicate = edge_tts.Communicate(text=cadence_text, voice=selected_voice, rate=rate_str)
        await communicate.save(output_path)

        if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
            raise RuntimeError("Audio file was not generated or is empty.")

        file_size = os.path.getsize(output_path)
        return {
            "format": "mp3",
            "file_size": file_size,
            "voice_used": selected_voice,
            "speed": speed,
            "engine": "edge",
        }
