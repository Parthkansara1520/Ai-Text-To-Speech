import React, { useState, useEffect, useCallback } from 'react';
import { Header } from './components/Header';
import { Hero } from './components/Hero';
import { TextEditor } from './components/TextEditor';
import { VoiceControls } from './components/VoiceControls';
import { AudioPlayer } from './components/AudioPlayer';
import { Toast } from './components/Toast';
import { EngineStatusModal } from './components/EngineStatusModal';
import { Voice, TTSEngineInfo, GenerationResponse, ToastMessage, LanguageMode } from './types';

const DEFAULT_SAMPLE_TEXTS: Record<LanguageMode, string> = {
  en: "Welcome to AI TTS Studio. Experience the next generation of neural voice synthesis with rich timbre, natural inflections, and studio-grade audio delivery.",
  gu: "નમસ્કાર અને સુપ્રભાત. AI TTS સ્ટુડિયોમાં આપનું હાર્દિક સ્વાગત છે. શુદ્ધ ગુજરાતી ઉચ્ચારણ સાથે ઉચ્ચ ગુણવત્તાવાળો અવાજ હવે તમારા માટે ઉપલબ્ધ છે.",
  hi: "नमस्कार। AI TTS स्टूडियो में आपका हार्दिक स्वागत है। शुद्ध उच्चारण, स्वाभाविक ठहराव और स्पष्टता के साथ भारतीय भाषाओं के लिए विशेष रूप से डिज़ाइन किया गया।"
};

export const App: React.FC = () => {
  // State
  const [languageMode, setLanguageMode] = useState<LanguageMode>('en');
  const [text, setText] = useState<string>(DEFAULT_SAMPLE_TEXTS.en);
  const [speed, setSpeed] = useState<number>(1.0);
  const [currentEngine, setCurrentEngine] = useState<string>('edge');
  const [engines, setEngines] = useState<TTSEngineInfo[]>([]);
  const [voices, setVoices] = useState<Voice[]>([]);
  const [selectedVoiceId, setSelectedVoiceId] = useState<string>('en-US-AriaNeural');

  const [isGenerating, setIsGenerating] = useState<boolean>(false);
  const [generationResult, setGenerationResult] = useState<GenerationResponse | null>(null);
  const [toasts, setToasts] = useState<ToastMessage[]>([]);
  const [isEngineModalOpen, setIsEngineModalOpen] = useState<boolean>(false);

  const addToast = (type: 'success' | 'error' | 'info', title: string, message: string) => {
    const id = `${Date.now()}-${Math.random()}`;
    setToasts((prev) => [...prev, { id, type, title, message }]);
  };

  const dismissToast = (id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  };

  // Switch language mode & update default voice/sample text
  const handleLanguageModeChange = (mode: LanguageMode) => {
    setLanguageMode(mode);

    // If current text matches one of the defaults, swap to the new default
    if (Object.values(DEFAULT_SAMPLE_TEXTS).includes(text.trim())) {
      setText(DEFAULT_SAMPLE_TEXTS[mode]);
    }

    const defaultVoiceMap: Record<LanguageMode, string> = {
      en: 'en-US-AriaNeural',
      gu: 'gu-IN-DhwaniNeural',
      hi: 'hi-IN-SwaraNeural'
    };
    const preferredId = defaultVoiceMap[mode];
    const preferredExists = voices.some((v) => v.id === preferredId);
    if (preferredExists) {
      setSelectedVoiceId(preferredId);
    } else {
      const modeVoice = voices.find((v) => (v.language || '').toLowerCase().startsWith(mode));
      if (modeVoice) {
        setSelectedVoiceId(modeVoice.id);
      }
    }
  };

  // Fetch initial system status and engines
  const fetchStatus = useCallback(async () => {
    try {
      const res = await fetch('/api/status');
      if (!res.ok) throw new Error(`HTTP error ${res.status}`);
      const data = await res.json();
      if (data.engines) {
        setEngines(data.engines);
        if (data.default_engine) {
          setCurrentEngine(data.default_engine);
        }
      }
    } catch (err: any) {
      console.warn("Could not connect to FastAPI /api/status:", err);
      // Fallback default state
      setEngines([
        {
          id: 'edge',
          display_name: 'Edge Neural TTS (High Definition)',
          description: 'Studio-grade neural speech synthesis with native Gujarati, Hindi, and English voices.',
          available: true,
          status_message: 'Edge TTS engine ready.',
          is_default: true,
        },
        {
          id: 'diagnostic',
          display_name: 'Diagnostic Synthesizer (Built-in)',
          description: 'Zero-dependency pure Python audio generator.',
          available: true,
          status_message: 'Always available.',
          is_default: false,
        },
        {
          id: 'kokoro',
          display_name: 'Kokoro TTS (Next-Gen 82M Neural)',
          description: 'State-of-the-art 82M parameter lightweight open-weights TTS model.',
          available: false,
          status_message: 'Install kokoro-onnx to enable.',
          is_default: false,
        }
      ]);
    }
  }, []);

  // Fetch voices whenever currentEngine changes
  const fetchVoices = useCallback(async (engineId: string) => {
    try {
      const res = await fetch(`/api/voices?engine=${encodeURIComponent(engineId)}`);
      if (!res.ok) throw new Error(`HTTP error ${res.status}`);
      const data = await res.json();
      if (data.voices && Array.isArray(data.voices)) {
        setVoices(data.voices);
        // Ensure selected voice aligns with current language mode
        const defaultVoiceMap: Record<LanguageMode, string> = {
          en: 'en-US-AriaNeural',
          gu: 'gu-IN-DhwaniNeural',
          hi: 'hi-IN-SwaraNeural'
        };
        const preferredId = defaultVoiceMap[languageMode];
        const preferredExists = data.voices.some((v: Voice) => v.id === preferredId);
        if (preferredExists) {
          setSelectedVoiceId(preferredId);
        } else {
          const modeVoice = data.voices.find((v: Voice) => (v.language || '').toLowerCase().startsWith(languageMode));
          if (modeVoice) {
            setSelectedVoiceId(modeVoice.id);
          } else if (data.voices.length > 0) {
            setSelectedVoiceId(data.voices[0].id);
          }
        }
      }
    } catch (err: any) {
      console.warn("Could not fetch voices:", err);
    }
  }, [languageMode]);

  useEffect(() => {
    fetchStatus();
  }, [fetchStatus]);

  useEffect(() => {
    if (currentEngine) {
      fetchVoices(currentEngine);
    }
  }, [currentEngine, fetchVoices]);

  // Handle Speech Generation
  const handleGenerate = async () => {
    const cleanText = text.trim();
    if (!cleanText) {
      addToast('error', 'Script Is Empty', 'Please enter some text in the script editor before generating speech.');
      return;
    }

    setIsGenerating(true);

    try {
      const response = await fetch('/api/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          text: cleanText,
          voice_id: selectedVoiceId,
          speed: speed,
          engine: currentEngine,
          language: languageMode,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        const errorDetail = data?.detail || `Server returned error (${response.status})`;
        throw new Error(errorDetail);
      }

      if (data.success && data.audio_url) {
        setGenerationResult(data);
        const langNames: Record<LanguageMode, string> = {
          en: 'English',
          gu: 'ગુજરાતી (Gujarati)',
          hi: 'हिंदी (Hindi)',
        };
        addToast(
          'success',
          'Master Track Synthesized',
          `Successfully synthesized ${langNames[languageMode]} audio (${data.filename}) using ${data.voice}.`
        );
      } else {
        throw new Error("API did not return a valid audio file URL.");
      }
    } catch (err: any) {
      console.error("Speech synthesis failed:", err);
      addToast('error', 'Generation Failed', err.message || 'An error occurred during audio synthesis.');
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="min-h-screen bg-mocha-900 text-amber-50 relative selection:bg-amber-600 selection:text-white">
      {/* Background ambient lighting */}
      <div className="fixed inset-0 ambient-glow pointer-events-none" />

      {/* Header */}
      <Header
        currentEngine={currentEngine}
        engines={engines}
        onOpenEngineModal={() => setIsEngineModalOpen(true)}
      />

      {/* Main Content Area */}
      <main className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-8">
        {/* Hero Section */}
        <Hero />

        {/* Studio Workspace Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          {/* Left Column: Script Editor & Dedicated Audio Player */}
          <div className="lg:col-span-7 space-y-6">
            <TextEditor
              text={text}
              onChange={setText}
              speed={speed}
              languageMode={languageMode}
            />

            <AudioPlayer
              generation={generationResult}
            />
          </div>

          {/* Right Column: Voice & Engine Delivery Controls */}
          <div className="lg:col-span-5 space-y-6 sticky top-24">
            <VoiceControls
              voices={voices}
              selectedVoiceId={selectedVoiceId}
              onVoiceChange={setSelectedVoiceId}
              speed={speed}
              onSpeedChange={setSpeed}
              currentEngine={currentEngine}
              onEngineChange={(engId) => {
                setCurrentEngine(engId);
              }}
              engines={engines}
              languageMode={languageMode}
              onLanguageModeChange={handleLanguageModeChange}
              onGenerate={handleGenerate}
              isGenerating={isGenerating}
              canGenerate={text.trim().length > 0}
            />
          </div>
        </div>
      </main>

      {/* Engine Configuration Modal */}
      <EngineStatusModal
        isOpen={isEngineModalOpen}
        onClose={() => setIsEngineModalOpen(false)}
        engines={engines}
        currentEngine={currentEngine}
        onSelectEngine={(id) => {
          setCurrentEngine(id);
          setIsEngineModalOpen(false);
        }}
      />

      {/* Notifications / Toast */}
      <Toast toasts={toasts} onDismiss={dismissToast} />

      {/* Footer */}
      <footer className="mt-16 border-t border-mocha-700/50 py-8 text-center text-xs text-mocha-400">
        <div className="max-w-7xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4">
          <p>© {new Date().getFullYear()} AI TTS Studio. Mocha & Champagne Gold Edition.</p>
          <div className="flex items-center space-x-4 text-mocha-300">
            <span>FastAPI Python Engine</span>
            <span>•</span>
            <span>English • ગુજરાતી • हिंदी</span>
            <span>•</span>
            <span className="text-gold-400 font-medium">Windows Compatible</span>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
