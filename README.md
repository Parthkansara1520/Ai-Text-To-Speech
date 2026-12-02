# AI TTS Studio 🎙️

> **Premium, Professional Text-to-Speech Web Application**  
> Crafted with Mocha Brown, Dark Espresso, Champagne Gold, and Burnt Amber aesthetics. Built with a **Python FastAPI** backend and a **React + Vite + TypeScript** frontend with an extensible multi-engine architecture (Edge Neural TTS, Windows SAPI5, and drop-in Kokoro TTS support).

---

## ✨ Features

- **Luxury Studio UI**: High-end aesthetic using rich espresso (`#150F0B`), mocha brown (`#2A1E14`), champagne gold (`#D4AF37`), and burnt amber (`#E06D1E`) with subtle glows, glassmorphism panels, and smooth animations.
- **Large Script Editor**: Real-time character counter (`/ 5,000`), word counter, dynamic estimated audio duration, 1-click sample presets (*Narration*, *Audiobook*, *Podcast*, *Commercial*), and clipboard paste.
- **Voice & Accent Matrix**: Curated neural voices across multiple languages (*English US/UK/AU/IN, Spanish, French, German, Japanese*). Filter by language, accent, and gender.
- **Precision Cadence Control**: Speech playback rate slider from `0.5x` (slow) to `2.0x` (double speed) with instant reset.
- **Dedicated Master Audio Player**:
  - Real HTML5 browser audio playback.
  - Interactive scrubbing seeker progress bar with elapsed and total duration timestamps.
  - Animated soundwave visualizer bars that bounce in sync with playing audio.
  - Volume slider and 1-click Mute/Unmute toggle.
  - Direct audio file download button (`.mp3` or `.wav`).
  - Strict validation: **never** displays fake players or false successes if generation fails.
- **Modular Multi-Engine Architecture**:
  - **Edge Neural TTS**: Studio-grade neural voices via Microsoft Edge services with zero local GPU or model weight requirements.
  - **Windows SAPI5 / pyttsx3**: Native Windows desktop offline synthesis.
  - **Kokoro TTS Ready**: Pluggable engine class ready for the 82M Kokoro open-weights model without touching frontend code.
  - **Built-in Diagnostic Synthesizer**: Pure Python zero-dependency audio generator for testing audio pipelines in any environment.
- **Windows Friendly**: Includes simple `.bat` scripts for 1-click execution.

---

## 📁 Project Structure

```
d:\ai_text-to_speech\
│
├── backend/                        # Python FastAPI Backend
│   ├── services/
│   │   ├── base.py                 # Abstract BaseTTSEngine contract
│   │   ├── edge_engine.py          # Microsoft Edge Neural TTS Engine
│   │   ├── sapi_engine.py          # Windows Native Desktop SAPI5 Engine
│   │   ├── kokoro_engine.py        # Pluggable Kokoro 82M Neural Engine
│   │   ├── diagnostic_engine.py    # Zero-dependency harmonic test engine
│   │   └── engine_manager.py       # Engine registry & request dispatcher
│   ├── static/                     # Built-in Web Client (FastAPI-served)
│   │   └── index.html              # Complete Mocha & Gold Studio UI
│   ├── audio_output/               # Generated audio files directory
│   ├── config.py                   # Environment configuration loader
│   ├── main.py                     # FastAPI REST API & static file server
│   ├── requirements.txt            # Python dependencies
│   ├── .env                        # Environment settings
│   ├── .env.example                # Example environment file
│   └── run.bat                     # Windows batch launcher for backend
│
├── frontend/                       # React + Vite + TypeScript Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.tsx          # Studio header & engine status indicator
│   │   │   ├── Hero.tsx            # Headline & feature badges
│   │   │   ├── TextEditor.tsx      # Script editor with metrics & presets
│   │   │   ├── VoiceControls.tsx   # Voice dropdown, language filter & speed slider
│   │   │   ├── AudioPlayer.tsx     # Dedicated player, waveform, and download
│   │   │   ├── Toast.tsx           # Success & error notifications
│   │   │   └── EngineStatusModal.tsx # Multi-engine configuration dialog
│   │   ├── types.ts                # TypeScript interfaces
│   │   ├── App.tsx                 # Main layout & API state management
│   │   ├── main.tsx                # React root mount
│   │   └── index.css               # Design system & Tailwind directives
│   ├── index.html                  # HTML entry point with luxury fonts
│   ├── package.json                # Dependencies & scripts
│   ├── tsconfig.json               # TypeScript config
│   ├── vite.config.ts              # Vite server & API proxy config
│   ├── tailwind.config.js          # Custom mocha & gold palette
│   └── run_frontend.bat            # Windows batch launcher for Vite
│
├── start.bat                       # Master 1-click Windows runner
└── README.md                       # Documentation & guide
```

---

## 🚀 Quick Start Guide (Windows CMD)

### Method 1: Instant Launch (Recommended for Beginners)

Double-click `start.bat` in the project root, or open Windows Command Prompt (`cmd.exe`) and run:

```cmd
cd /d d:\ai_text-to_speech
start.bat
```

This will automatically:
1. Verify your Python environment.
2. Install lightweight dependencies from `backend/requirements.txt`.
3. Launch the FastAPI server at `http://127.0.0.1:8000`.
4. Open the studio application directly in your default web browser.

---

### Method 2: Manual Step-by-Step Setup

#### 1. Backend Setup (Python FastAPI)

Open Windows Command Prompt:

```cmd
cd /d d:\ai_text-to_speech\backend

REM Install lightweight backend dependencies
pip install -r requirements.txt

REM Start the backend server
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Once running:
- Open your browser to: **`http://127.0.0.1:8000`**
- Interactive Swagger API docs: **`http://127.0.0.1:8000/docs`**

#### 2. Frontend Development Setup (React + Vite + TypeScript)

If you have [Node.js](https://nodejs.org/) installed, open a **separate** Command Prompt window:

```cmd
cd /d d:\ai_text-to_speech\frontend

REM Install React and Vite dependencies
npm install

REM Start Vite development server
npm run dev
```

The Vite dev server will start at **`http://localhost:5173`** and automatically proxy API calls to the FastAPI backend.

---

## 🧠 Future Kokoro TTS Integration

The application is engineered with an abstract `BaseTTSEngine` so Kokoro TTS can be plugged in without rewriting or modifying the frontend.

### To enable Kokoro TTS in the future:

1. **Install Kokoro runtime:**
   ```cmd
   pip install kokoro-onnx soundfile
   ```

2. **Download Kokoro Model Files:**
   Create a folder `backend\models` and place the following files inside:
   - `kokoro-v0_19.onnx` (82M weights)
   - `voices.bin`

3. **Select Kokoro in the UI:**
   In **AI TTS Studio**, click the **Engine** badge in the header or select **Kokoro TTS (Next-Gen 82M Neural Model)** in the engine dropdown. The application will synthesize speech using Kokoro.

---

## 🛠️ REST API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/status` | `GET` | Returns system status, loaded engines, and availability states. |
| `/api/voices` | `GET` | Returns available voices (supports `?engine=edge` filter). |
| `/api/generate` | `POST` | Synthesizes speech from `{ text, voice_id, speed, engine }`. |
| `/api/audio/{filename}` | `GET` | Streams synthesized audio with HTTP byte-range seeking & download. |

---

## 🎨 Color Palette Specifications

- **Dark Espresso**: `#150F0B` / `#1C140E` (Deep background and elevated cards)
- **Mocha Brown**: `#2A1E14` / `#3D2B1F` (Borders, input fields, and panels)
- **Champagne Gold**: `#D4AF37` / `#F3E5AB` / `#E5C365` (Text gradients, icons, badges, and seeker)
- **Burnt Amber**: `#CC5500` / `#E06D1E` / `#FF8838` (Call-to-action buttons, glow accents)
