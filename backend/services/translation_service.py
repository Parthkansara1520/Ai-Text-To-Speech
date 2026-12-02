"""
Translation Service for AI TTS Studio.
Provides robust, zero-cost neural translation between 100+ languages
using the high-availability Chrome translation engine with async HTTP.
"""
import sys
import logging
from typing import Dict, Any, List, Optional
import httpx

logger = logging.getLogger("ai_tts_studio.translation")

# Supported primary languages with display names and Edge TTS locale prefixes
SUPPORTED_LANGUAGES = [
    {"code": "gu", "name": "Gujarati (ગુજરાતી)", "tts_locale": "gu-IN", "default_voice": "gu-IN-DhwaniNeural"},
    {"code": "hi", "name": "Hindi (हिन्दी)", "tts_locale": "hi-IN", "default_voice": "hi-IN-SwaraNeural"},
    {"code": "en", "name": "English", "tts_locale": "en-US", "default_voice": "en-US-AriaNeural"},
    {"code": "fr", "name": "French (Français)", "tts_locale": "fr-FR", "default_voice": "fr-FR-DeniseNeural"},
    {"code": "es", "name": "Spanish (Español)", "tts_locale": "es-ES", "default_voice": "es-ES-ElviraNeural"},
    {"code": "de", "name": "German (Deutsch)", "tts_locale": "de-DE", "default_voice": "de-DE-KatjaNeural"},
    {"code": "ja", "name": "Japanese (日本語)", "tts_locale": "ja-JP", "default_voice": "ja-JP-NanamiNeural"},
    {"code": "it", "name": "Italian (Italiano)", "tts_locale": "it-IT", "default_voice": "it-IT-ElsaNeural"},
    {"code": "pt", "name": "Portuguese (Português)", "tts_locale": "pt-BR", "default_voice": "pt-BR-FranciscaNeural"},
    {"code": "ru", "name": "Russian (Русский)", "tts_locale": "ru-RU", "default_voice": "ru-RU-SvetlanaNeural"},
    {"code": "ar", "name": "Arabic (العربية)", "tts_locale": "ar-SA", "default_voice": "ar-SA-ZariyahNeural"},
    {"code": "zh", "name": "Chinese (Mandarin / 中文)", "tts_locale": "zh-CN", "default_voice": "zh-CN-XiaoxiaoNeural"},
    {"code": "mr", "name": "Marathi (मराठी)", "tts_locale": "mr-IN", "default_voice": "mr-IN-AarohiNeural"},
    {"code": "ta", "name": "Tamil (தமிழ்)", "tts_locale": "ta-IN", "default_voice": "ta-IN-PallaviNeural"},
    {"code": "te", "name": "Telugu (తెలుగు)", "tts_locale": "te-IN", "default_voice": "te-IN-ShrutiNeural"},
    {"code": "bn", "name": "Bengali (বাংলা)", "tts_locale": "bn-IN", "default_voice": "bn-IN-TanishaaNeural"},
]

# Quick code lookup
LANG_MAP = {l["code"]: l for l in SUPPORTED_LANGUAGES}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
}


class TranslationService:
    """Async translation service connecting to verified neural endpoints."""

    def __init__(self, timeout_sec: float = 8.0):
        self.timeout = timeout_sec

    def get_supported_languages(self) -> List[Dict[str, str]]:
        """Return list of supported languages."""
        return SUPPORTED_LANGUAGES

    def get_voice_for_language(self, lang_code: str) -> Optional[str]:
        """Return the default neural voice for a language code."""
        info = LANG_MAP.get(lang_code)
        return info["default_voice"] if info else None

    async def translate(
        self,
        text: str,
        target_lang: str,
        source_lang: str = "en"
    ) -> Dict[str, Any]:
        """
        Translate text from source_lang to target_lang.
        Raises ValueError for invalid inputs or RuntimeError if translation fails.
        """
        cleaned_text = (text or "").strip()
        if not cleaned_text:
            raise ValueError("Input text cannot be empty.")

        src = (source_lang or "auto").strip().lower()
        tgt = (target_lang or "").strip().lower()

        if not tgt:
            raise ValueError("Target language must be specified.")

        if src != "auto" and src == tgt:
            raise ValueError("Source language and target language cannot be the same.")

        # Primary translation endpoint: Google Chrome Dictionary translation engine
        primary_url = "https://clients5.google.com/translate_a/t"
        params = {
            "client": "dict-chrome-ex",
            "sl": src,
            "tl": tgt,
            "q": cleaned_text,
        }

        async with httpx.AsyncClient(timeout=self.timeout, follow_redirects=True) as client:
            try:
                response = await client.get(primary_url, params=params, headers=HEADERS)
                if response.status_code == 200:
                    data = response.json()
                    translated_text = self._extract_translation(data)
                    if translated_text:
                        return {
                            "original_text": cleaned_text,
                            "translated_text": translated_text,
                            "source_lang": src,
                            "target_lang": tgt,
                            "service": "chrome_rpc"
                        }
                    else:
                        raise RuntimeError("Translation engine returned an empty result.")
                else:
                    logger.warning(
                        "Primary translation endpoint returned HTTP %s: %s",
                        response.status_code,
                        response.text[:200]
                    )
            except httpx.RequestError as exc:
                logger.warning("Primary translation request failed: %s", exc)

            # Secondary fallback: Google single RPC with client=gtx
            fallback_url = "https://translate.googleapis.com/translate_a/single"
            fallback_params = {
                "client": "gtx",
                "sl": src,
                "tl": tgt,
                "dt": "t",
                "q": cleaned_text,
            }

            try:
                fb_response = await client.get(fallback_url, params=fallback_params, headers=HEADERS)
                if fb_response.status_code == 200:
                    fb_data = fb_response.json()
                    # fb_data[0] contains list of [[translated_seg, orig_seg], ...]
                    segments = fb_data[0] if fb_data and isinstance(fb_data, list) else []
                    translated_text = "".join(
                        seg[0] for seg in segments if isinstance(seg, list) and seg and seg[0]
                    ).strip()

                    detected_source = fb_data[2] if len(fb_data) > 2 and isinstance(fb_data[2], str) else src

                    if translated_text:
                        return {
                            "original_text": cleaned_text,
                            "translated_text": translated_text,
                            "source_lang": src,
                            "target_lang": tgt,
                            "detected_source": detected_source,
                            "service": "gtx_rpc"
                        }
            except Exception as fb_exc:
                logger.warning("Fallback translation request also failed: %s", fb_exc)

        # If both attempts failed, raise transparent error
        raise RuntimeError(
            f"Translation from '{src}' to '{tgt}' could not be completed. "
            "Please verify your network connection or try a different language pair."
        )

    def _extract_translation(self, data: Any) -> str:
        """Extract translated string safely from JSON response."""
        if isinstance(data, list):
            if len(data) == 0:
                return ""
            first = data[0]
            if isinstance(first, str):
                return " ".join([item for item in data if isinstance(item, str)]).strip()
            if isinstance(first, list):
                # nested list format
                texts = []
                for item in data:
                    if isinstance(item, list) and len(item) > 0 and isinstance(item[0], str):
                        texts.append(item[0])
                    elif isinstance(item, str):
                        texts.append(item)
                return " ".join(texts).strip()
        elif isinstance(data, str):
            return data.strip()
        return ""


# Singleton instance
translation_service = TranslationService()
