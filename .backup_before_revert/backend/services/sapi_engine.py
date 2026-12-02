"""
Windows SAPI5 / pyttsx3 Local Speech Synthesis Engine.
Provides native offline TTS on Windows without internet connection.
"""
import os
import asyncio
from typing import List, Dict, Any, Tuple, Optional
from .base import BaseTTSEngine


class WindowsSAPIEngine(BaseTTSEngine):
    @property
    def id(self) -> str:
        return "sapi"

    @property
    def display_name(self) -> str:
        return "Windows SAPI5 (Local Desktop Offline)"

    @property
    def description(self) -> str:
        return "Windows native desktop speech engine (requires Windows desktop audio host or pyttsx3)."

    async def is_available(self) -> Tuple[bool, str]:
        # Fast check: pyttsx3
        try:
            import pyttsx3
            return True, "pyttsx3 is installed and ready for local speech."
        except ImportError:
            pass

        # Check win32com without blocking COM hangs
        try:
            import win32com.client
            return True, "Windows SAPI COM library available (active on desktop host)."
        except ImportError:
            pass

        return False, "pyttsx3 or SAPI COM not installed. Run 'pip install pyttsx3' for offline desktop voices."

    async def get_voices(self, language: Optional[str] = None) -> List[Dict[str, Any]]:
        # Return standard Windows desktop voice definitions
        return [
            {"id": "sapi_david", "name": "Microsoft David Desktop (English US)", "gender": "Male", "language": "en-US", "language_name": "English (US)"},
            {"id": "sapi_zira", "name": "Microsoft Zira Desktop (English US)", "gender": "Female", "language": "en-US", "language_name": "English (US)"},
        ]

    async def generate_speech(
        self,
        text: str,
        voice_id: str,
        speed: float,
        output_path: str
    ) -> Dict[str, Any]:
        loop = asyncio.get_event_loop()

        def _synthesize():
            # Try pyttsx3 first if installed
            try:
                import pyttsx3
                engine = pyttsx3.init()
                engine.setProperty("rate", int(200 * speed))
                engine.save_to_file(text, output_path)
                engine.runAndWait()
                return True
            except Exception:
                pass

            # Try win32com
            try:
                import win32com.client
                speaker = win32com.client.Dispatch("SAPI.SpVoice")
                rate = int(round((speed - 1.0) * 10))
                speaker.Rate = max(-10, min(10, rate))

                stream = win32com.client.Dispatch("SAPI.SpFileStream")
                # 3 = SSFMCreateForWrite
                stream.Open(output_path, 3, False)
                speaker.AudioOutputStream = stream
                speaker.Speak(text)
                stream.Close()
                return True
            except Exception as e:
                raise RuntimeError(
                    f"Windows SAPI voice synthesis failed on this machine: {str(e)}. "
                    "For high-quality neural voices, install edge-tts: 'pip install edge-tts'"
                )

        await loop.run_in_executor(None, _synthesize)

        if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
            raise RuntimeError("Generated SAPI audio file is missing or empty.")

        return {
            "format": "wav",
            "file_size": os.path.getsize(output_path),
            "voice_used": voice_id,
            "speed": speed,
            "engine": "sapi",
        }
