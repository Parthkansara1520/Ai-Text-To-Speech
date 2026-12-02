"""
Microsoft Edge Neural TTS Engine implementation.
Provides ultra-realistic, natural-sounding AI voices with dedicated support for:
1. English (Natural pacing, clear intonation, multiple regional accents)
2. Gujarati (Native Gujarati Unicode text, Dhwani & Niranjan neural voices)
3. Hindi (Native Hindi Devanagari text, Swara & Madhur neural voices)
"""
import os
import re
import asyncio
from typing import List, Dict, Any, Tuple, Optional
from .base import BaseTTSEngine

# Explicitly curated neural voices for the 3 main pronunciation modes
LANGUAGE_VOICES = {
    # 1. Gujarati Pronunciation Mode
    "gu": [
        {
            "id": "gu-IN-DhwaniNeural",
            "name": "Dhwani (ધ્વનિ) • Female",
            "gender": "Female",
            "language": "gu-IN",
            "language_mode": "gu",
            "language_name": "Gujarati (ગુજરાતી)",
            "style": "Natural, clear articulation for native Gujarati literature & speech."
        },
        {
            "id": "gu-IN-NiranjanNeural",
            "name": "Niranjan (નિરંજન) • Male",
            "gender": "Male",
            "language": "gu-IN",
            "language_mode": "gu",
            "language_name": "Gujarati (ગુજરાતી)",
            "style": "Warm, confident male tone for narration and formal address."
        },
    ],
    # 2. Hindi Pronunciation Mode
    "hi": [
        {
            "id": "hi-IN-SwaraNeural",
            "name": "Swara (स्वरा) • Female",
            "gender": "Female",
            "language": "hi-IN",
            "language_mode": "hi",
            "language_name": "Hindi (हिंदी)",
            "style": "Expressive, melodious voiceover for Hindi Devanagari script."
        },
        {
            "id": "hi-IN-MadhurNeural",
            "name": "Madhur (मधुर) • Male",
            "gender": "Male",
            "language": "hi-IN",
            "language_mode": "hi",
            "language_name": "Hindi (हिंदी)",
            "style": "Deep, resonant male voice with authentic Hindi cadence and pauses."
        },
    ],
    # 3. English Pronunciation Mode
    "en": [
        {
            "id": "en-US-AriaNeural",
            "name": "Aria (Natural & Expressive) • Female",
            "gender": "Female",
            "language": "en-US",
            "language_mode": "en",
            "language_name": "English (US)",
            "style": "Dynamic emotional range, ideal for narration and storytelling."
        },
        {
            "id": "en-US-GuyNeural",
            "name": "Guy (Professional & Warm) • Male",
            "gender": "Male",
            "language": "en-US",
            "language_mode": "en",
            "language_name": "English (US)",
            "style": "Authoritative corporate narration, podcasting, and explainers."
        },
        {
            "id": "en-US-JennyNeural",
            "name": "Jenny (Conversational & Clear) • Female",
            "gender": "Female",
            "language": "en-US",
            "language_mode": "en",
            "language_name": "English (US)",
            "style": "Friendly, modern conversational delivery."
        },
        {
            "id": "en-GB-SoniaNeural",
            "name": "Sonia (British Refined) • Female",
            "gender": "Female",
            "language": "en-GB",
            "language_mode": "en",
            "language_name": "English (UK)",
            "style": "Polished British Received Pronunciation."
        },
        {
            "id": "en-GB-RyanNeural",
            "name": "Ryan (British Modern) • Male",
            "gender": "Male",
            "language": "en-GB",
            "language_mode": "en",
            "language_name": "English (UK)",
            "style": "Contemporary British male voice with natural inflections."
        },
        {
            "id": "en-IN-NeerjaNeural",
            "name": "Neerja (Indian English) • Female",
            "gender": "Female",
            "language": "en-IN",
            "language_mode": "en",
            "language_name": "English (India)",
            "style": "Indian English cadence with pristine clarity."
        },
        {
            "id": "en-IN-PrabhatNeural",
            "name": "Prabhat (Indian English) • Male",
            "gender": "Male",
            "language": "en-IN",
            "language_mode": "en",
            "language_name": "English (India)",
            "style": "Warm Indian English presentation."
        },
    ],
}

# Aggregate list of all core voices
ALL_CURATED_VOICES = (
    LANGUAGE_VOICES["en"] +
    LANGUAGE_VOICES["gu"] +
    LANGUAGE_VOICES["hi"]
)


def preprocess_speech_text(text: str) -> str:
    """
    Enhance sentence pauses and natural cadence without altering any words.
    Crucial for native Gujarati and Hindi Devanagari text:
    - Never translates or transliterates user text.
    - Preserves all Unicode glyphs, matras, halants, and nuktas.
    - Adds natural spacing after sentence dandas (।, ॥) and punctuation marks so
      the neural speech engine pauses organically between phrases.
    """
    if not text:
        return ""

    cleaned = text.strip()

    # 1. Purnaviram (।) and Double Purnaviram (॥) in Indic scripts:
    # Ensure danda followed immediately by a non-space char has a following space
    # so the neural synthesizer generates a natural breath/sentence pause
    cleaned = re.sub(r'([।॥])([^\s])', r'\1 \2', cleaned)

    # 2. Standard punctuation marks (, ; : ? ! .) - ensure space after punctuation if missing
    cleaned = re.sub(r'([,;:?!])([^\s0-9])', r'\1 \2', cleaned)

    # 3. Normalize multiple whitespace and excessive punctuation dots (.... -> ...)
    cleaned = re.sub(r'\.{4,}', '...', cleaned)
    cleaned = re.sub(r'[ \t]+', ' ', cleaned)

    return cleaned


class EdgeTTSEngine(BaseTTSEngine):
    @property
    def id(self) -> str:
        return "edge"

    @property
    def display_name(self) -> str:
        return "Edge Neural TTS (English, Gujarati, Hindi)"

    @property
    def description(self) -> str:
        return "High-definition neural speech with dedicated English, Gujarati, and Hindi pronunciation modes."

    async def is_available(self) -> Tuple[bool, str]:
        try:
            import edge_tts
            return True, "Edge TTS neural engine is installed and active."
        except ImportError:
            return False, "edge-tts is not installed. Run 'pip install edge-tts' in your command prompt."

    async def get_voices(self, language: Optional[str] = None) -> List[Dict[str, Any]]:
        # Map language filter: "gu" -> Gujarati, "hi" -> Hindi, "en" -> English
        if language:
            lang_key = language.lower()
            if lang_key in ("gu", "gu-in", "gujarati"):
                return LANGUAGE_VOICES["gu"]
            elif lang_key in ("hi", "hi-in", "hindi"):
                return LANGUAGE_VOICES["hi"]
            elif lang_key in ("en", "en-us", "en-gb", "en-in", "english"):
                return LANGUAGE_VOICES["en"]

        # Default: return all curated voices
        return ALL_CURATED_VOICES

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

        # Preprocess text for natural pauses without altering words
        processed_text = preprocess_speech_text(text)

        # Convert numeric speed (0.5 to 2.0) into Edge TTS rate percentage string
        rate_diff = int(round((speed - 1.0) * 100))
        rate_str = f"+{rate_diff}%" if rate_diff >= 0 else f"{rate_diff}%"

        # Determine voice ID, fallback to Aria if unknown
        selected_voice = voice_id or "en-US-AriaNeural"

        # Ensure parent directory exists
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

        # Communicate receives the raw native Unicode text unchanged
        communicate = edge_tts.Communicate(
            text=processed_text,
            voice=selected_voice,
            rate=rate_str
        )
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
            "characters_processed": len(processed_text),
        }
