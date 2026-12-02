"""
Built-in Diagnostic Synthesizer for AI TTS Studio.
Generates genuine musical sine/chime audio directly using Python's standard 'wave' and 'math' libraries.
Requires ZERO external packages, ZERO network, and ZERO audio hardware.
Instantaneous pure Python WAV synthesis.
"""
import os
import math
import wave
import struct
from typing import List, Dict, Any, Tuple, Optional
from .base import BaseTTSEngine


class DiagnosticEngine(BaseTTSEngine):
    @property
    def id(self) -> str:
        return "diagnostic"

    @property
    def display_name(self) -> str:
        return "Diagnostic Audio Synthesizer (Built-in)"

    @property
    def description(self) -> str:
        return "Zero-dependency pure Python audio generator for testing browser audio player, waveforms, and downloads."

    async def is_available(self) -> Tuple[bool, str]:
        return True, "Built-in diagnostic generator is ready without external packages."

    async def get_voices(self, language: Optional[str] = None) -> List[Dict[str, Any]]:
        return [
            {"id": "chime_ambient", "name": "Studio Ambient Chime (Tonal)", "gender": "Neutral", "language": "en-US", "language_name": "Studio Tone"},
            {"id": "chime_warm", "name": "Warm Golden Arpeggio (Tonal)", "gender": "Neutral", "language": "en-US", "language_name": "Studio Tone"},
            {"id": "chime_soft", "name": "Soft Mocha Bell (Tonal)", "gender": "Neutral", "language": "en-US", "language_name": "Studio Tone"},
        ]

    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        # Fast generation: Pre-calculate one cycle of harmonic waveform and repeat
        sample_rate = 16000
        words_count = max(1, len(text.split()))
        duration = min(6.0, max(1.0, (words_count * 0.3) / max(0.25, speed)))

        freq = 440.0
        if "warm" in voice_id:
            freq = 523.25  # C5
        elif "soft" in voice_id:
            freq = 329.63  # E4

        cycle_len = int(sample_rate / freq)
        # Precompute 1 cycle
        cycle_bytes = bytearray()
        for i in range(cycle_len):
            t = i / sample_rate
            val = math.sin(2 * math.pi * freq * t) * 0.7 + math.sin(4 * math.pi * freq * t) * 0.2
            sample_int = int(max(-32767, min(32767, val * 24000)))
            cycle_bytes.extend(struct.pack("<h", sample_int))

        total_cycles = int((sample_rate * duration) / cycle_len)
        full_data = cycle_bytes * total_cycles

        # Ensure parent directory exists
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

        with wave.open(output_path, "wb") as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(full_data)

        return {
            "format": "wav",
            "file_size": os.path.getsize(output_path),
            "voice_used": voice_id,
            "speed": speed,
            "duration": round(duration, 2),
            "engine": "diagnostic",
            "note": "Diagnostic tone verification. Install 'edge-tts' for AI neural voiceover.",
        }
