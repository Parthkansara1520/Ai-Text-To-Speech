import React, { useState, useEffect, useCallback } from 'react';
import { Header } from './components/Header';
import { Hero } from './components/Hero';
import { TextEditor } from './components/TextEditor';
import { VoiceControls } from './components/VoiceControls';
import { AudioPlayer } from './components/AudioPlayer';
import { Toast } from './components/Toast';
import { EngineStatusModal } from './components/EngineStatusModal';
import { Voice, TTSEngineInfo, GenerationResponse, ToastMessage } from './types';

export const App: React.FC = () => {
  // State
  const [text, setText] = useState<string>(
    "Welcome to AI TTS Studio. Experience the next generation of neural voice synthesis with rich timbre, natural inflections, and studio-grade audio delivery."
  );
  const [speed, setSpeed] = useState<number>(1.0);
  const [currentEngine, setCurrentEngine] = useState<string>('edge');
  const [engines, setEngines] = useState<TTSEngineInfo[]>([]);
  const [voices, setVoices] = useState<Voice[]>([]);
  const [selectedVoiceId, setSelectedVoiceId] = useState<string>('en-US-AriaNeural');
  const [selectedLanguage, setSelectedLanguage] = useState<string>('all');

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

  // Fetch initial system status and engines
  const fetchStatus = useCallback(async () => {
    try {
      const res = await fetch('/api/status');
      if (!res.ok) throw new Error(`HTTP error ${res.status}`);
      const data = await res.json();
      if (data.engines) {
        setEngines(data.engines);
        // If current engine not set or not in engines, set to default
        if (data.default_engine) {
          setCurrentEngine(data.default_engine);
        }
      }
    } catch (err: any) {
      console.warn("Could not connect to FastAPI /api/status:", err);
      // Fallback default state so UI remains functional
            setEngines([
        {
          id: 'edge',
          display_name: 'Edge Neural TTS (High Definition)',
          description: 'Studio-grade neural speech synthesis with over 40 natural voices.',
          available: true,
          status_message: 'Edge TTS engine ready.',
          is_default: true,
        },
        {
          id: 'chatterbox',
          display_name: 'Chatterbox TTS (Local Neural Engine)',
          description: 'Free open-source neural TTS running 100% locally with expressive voice DIVINE.',
          available: false,
          status_message: 'Chatterbox dependencies not installed yet.',
          is_default: false,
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
        if (data.voices.length > 0) {
          // Keep existing selection if valid for new engine, else select first
          const exists = data.voices.some((v: Voice) => v.id === selectedVoiceId);
          if (!exists) {
            setSelectedVoiceId(data.voices[0].id);
          }
        }
      }
    } catch (err: any) {
      console.warn("Could not fetch voices:", err);
    }
  }, [selectedVoiceId]);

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
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        // Clear audio result or do not display fake success
        const errorDetail = data?.detail || `Server returned error (${response.status})`;
        throw new Error(errorDetail);
      }

      if (data.success && data.audio_url) {
        setGenerationResult(data);
        addToast(
          'success',
          'Master Track Synthesized',
          `Successfully generated ${data.filename} (${data.format.toUpperCase()}) using ${data.engine} engine.`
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
                setSelectedLanguage('all');
              }}
              engines={engines}
              selectedLanguage={selectedLanguage}
              onLanguageChange={setSelectedLanguage}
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
            <span>React Vite TypeScript</span>
            <span>•</span>
            <span className="text-gold-400 font-medium">Windows Compatible</span>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
