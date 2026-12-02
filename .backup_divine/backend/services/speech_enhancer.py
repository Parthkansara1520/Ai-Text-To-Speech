"""
Speech Enhancer for AI TTS Studio.
Provides cadence normalization, sentence boundary pauses, and Indic script punctuation enhancement
to ensure natural neural vocal pacing without changing any words or vocabulary.
"""
import re

from typing import Optional

def enhance_speech_text(text: str, lang_code: Optional[str] = None) -> str:
    """
    Format punctuation and pauses to improve neural speech cadence.
    Does NOT alter words, grammar, or vocabulary.
    """
    if not text:
        return ""

    cleaned = text.strip()

    # Normalize excessive whitespace
    cleaned = re.sub(r'[ \t]+', ' ', cleaned)
    cleaned = re.sub(r'\n{3,}', '\n\n', cleaned)

    # Indic scripts (Hindi, Gujarati, Sanskrit, Marathi):
    # Ensure danda (।) and double danda (॥) have trailing spaces for natural sentence pauses
    cleaned = re.sub(r'।(?!\s)', '। ', cleaned)
    cleaned = re.sub(r'॥(?!\s)', '॥ ', cleaned)

    # Ensure commas, semicolons, colons have a single space following them for breath pause
    cleaned = re.sub(r'([,;:])(?!\s)', r'\1 ', cleaned)

    # Ensure question marks and exclamation marks have space after them if followed by text
    cleaned = re.sub(r'([?!])(?!\s)', r'\1 ', cleaned)

    # Clean any resulting double spaces
    cleaned = re.sub(r' +', ' ', cleaned)

    return cleaned.strip()
