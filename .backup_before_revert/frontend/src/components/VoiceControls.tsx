import React, { useMemo } from 'react';
import { Mic, Globe, Gauge, Loader2, Sparkles, SlidersHorizontal, Volume2 } from 'lucide-react';
import { Voice, TTSEngineInfo, LanguageMode } from '../types';

interface VoiceControlsProps {
  voices: Voice[];
  selectedVoiceId: string;
  onVoiceChange: (voiceId: string) => void;
  speed: number;
  onSpeedChange: (speed: number) => void;
  currentEngine: string;
  onEngineChange: (engineId: string) => void;
  engines: TTSEngineInfo[];
  languageMode: LanguageMode;
  onLanguageModeChange: (mode: LanguageMode) => void;
  onGenerate: () => void;
  isGenerating: boolean;
  canGenerate: boolean;
}

const LANGUAGE_MODES: Array<{
  id: LanguageMode;
  label: string;
  native: string;
  sub: string;
  flag: string;
}> = [
  { id: 'en', label: 'English', native: 'English', sub: 'Natural Pacing & Stress', flag: '🇬🇧' },
  { id: 'gu', label: 'Gujarati', native: 'ગુજરાતી', sub: 'Native Unicode Script', flag: '🇮🇳' },
  { id: 'hi', label: 'Hindi', native: 'हिंदी', sub: 'Native Devanagari Script', flag: '🇮🇳' },
];

export const VoiceControls: React.FC<VoiceControlsProps> = ({
  voices,
  selectedVoiceId,
  onVoiceChange,
  speed,
  onSpeedChange,
  currentEngine,
  onEngineChange,
  engines,
  languageMode,
  onLanguageModeChange,
  onGenerate,
  isGenerating,
  canGenerate,
}) => {
  // Filter voices by active Language Mode
  const filteredVoices = useMemo(() => {
    return voices.filter((v) => {
      const code = (v.language || '').toLowerCase();
      if (languageMode === 'gu') {
        return code.startsWith('gu');
      } else if (languageMode === 'hi') {
        return code.startsWith('hi');
      } else {
        return code.startsWith('en');
      }
    });
  }, [voices, languageMode]);

  const activeModeInfo = LANGUAGE_MODES.find((m) => m.id === languageMode) || LANGUAGE_MODES[0];

  return (
    <div className="glass-panel rounded-2xl p-5 sm:p-6 space-y-6">
      {/* Title */}
      <div className="flex items-center justify-between pb-3 border-b border-mocha-600/40">
        <div className="flex items-center space-x-2 text-gold-300">
          <SlidersHorizontal className="w-4 h-4 text-gold-400" />
          <span className="text-sm font-semibold tracking-wide">Pronunciation & Voice Controls</span>
        </div>
        <span className="text-xs text-mocha-300 font-medium">
          {filteredVoices.length} {filteredVoices.length === 1 ? 'Voice' : 'Voices'} Available
        </span>
      </div>

      {/* 3 Main Language Modes Selector */}
      <div className="space-y-2">
        <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300 flex items-center justify-between">
          <span className="flex items-center space-x-1.5">
            <Globe className="w-3.5 h-3.5 text-gold-400 inline" />
            <span>Language & Pronunciation Mode</span>
          </span>
          <span className="text-[10px] text-gold-400 font-mono font-medium">100% Unchanged Text</span>
        </label>
        <div className="grid grid-cols-3 gap-2 p-1.5 bg-mocha-950/70 rounded-xl border border-mocha-700/60">
          {LANGUAGE_MODES.map((mode) => {
            const isActive = languageMode === mode.id;
            return (
              <button
                key={mode.id}
                type="button"
                onClick={() => onLanguageModeChange(mode.id)}
                className={`flex flex-col items-center justify-center py-2.5 px-2 rounded-lg text-xs font-medium transition-all ${
                  isActive
                    ? 'bg-gradient-to-r from-amber-600 to-gold-600 text-white shadow-md shadow-amber-900/40 font-bold border border-gold-400/40'
                    : 'text-mocha-300 hover:text-amber-100 hover:bg-mocha-800/60'
                }`}
              >
                <span className="text-base leading-none mb-1">{mode.flag}</span>
                <span className="text-xs leading-tight font-semibold">{mode.native}</span>
                <span className={`text-[10px] leading-tight mt-0.5 ${isActive ? 'text-gold-100 font-medium' : 'text-mocha-400'}`}>
                  {mode.label}
                </span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Engine Selection & Mode Notice */}
      <div className="space-y-1.5">
        <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300">
          Synthesis Engine
        </label>
        <div className="relative">
          <select
            value={currentEngine}
            onChange={(e) => onEngineChange(e.target.value)}
            className="w-full bg-mocha-800/80 text-amber-50 rounded-xl px-3.5 py-2.5 text-sm border border-mocha-600/60 focus:border-gold-500/60 focus:ring-2 focus:ring-gold-500/20 focus:outline-none appearance-none cursor-pointer pr-10 transition-all font-medium"
          >
            {engines.map((eng) => (
              <option key={eng.id} value={eng.id} className="bg-mocha-900 text-amber-50">
                {eng.display_name} {eng.available ? '✓' : '(Setup Req.)'}
              </option>
            ))}
          </select>
          <div className="pointer-events-none absolute inset-y-0 right-0 flex items-center px-3 text-gold-400">
            <svg className="w-4 h-4 fill-current" viewBox="0 0 20 20">
              <path d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" />
            </svg>
          </div>
        </div>
      </div>

      {/* Voice Selection Dropdown */}
      <div className="space-y-1.5">
        <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300 flex items-center justify-between">
          <span className="flex items-center space-x-1.5">
            <Mic className="w-3.5 h-3.5 text-gold-400" />
            <span>Speaker Voice Profile</span>
          </span>
          <span className="text-[11px] text-gold-300/80 font-mono">
            {activeModeInfo.native} Neural
          </span>
        </label>
        <div className="relative">
          <select
            value={selectedVoiceId}
            onChange={(e) => onVoiceChange(e.target.value)}
            className="w-full bg-mocha-800/80 text-amber-50 rounded-xl px-3.5 py-3 text-sm border border-mocha-600/60 focus:border-gold-500/60 focus:ring-2 focus:ring-gold-500/20 focus:outline-none appearance-none cursor-pointer pr-10 transition-all font-medium"
          >
            {filteredVoices.length > 0 ? (
              filteredVoices.map((v) => (
                <option key={v.id} value={v.id} className="bg-mocha-900 text-amber-50">
                  {v.name} • {v.gender} ({v.language})
                </option>
              ))
            ) : (
              <option value="" disabled className="bg-mocha-900 text-mocha-400">
                No voices found for this engine in {activeModeInfo.label}
              </option>
            )}
          </select>
          <div className="pointer-events-none absolute inset-y-0 right-0 flex items-center px-3 text-gold-400">
            <svg className="w-4 h-4 fill-current" viewBox="0 0 20 20">
              <path d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" />
            </svg>
          </div>
        </div>
      </div>

      {/* Speech Speed Control */}
      <div className="bg-mocha-800/40 rounded-xl p-4 border border-mocha-600/40 space-y-2">
        <div className="flex items-center justify-between text-xs">
          <span className="font-semibold text-mocha-300 flex items-center space-x-1.5">
            <Gauge className="w-3.5 h-3.5 text-amber-400" />
            <span>Speech Cadence & Speed</span>
          </span>
          <div className="flex items-center space-x-2">
            <span className="font-mono font-bold text-gold-400 bg-mocha-900/80 px-2 py-0.5 rounded border border-gold-500/25">
              {speed.toFixed(2)}x
            </span>
            {speed !== 1.0 && (
              <button
                type="button"
                onClick={() => onSpeedChange(1.0)}
                className="text-[11px] text-mocha-400 hover:text-gold-300 underline transition-colors"
              >
                Reset
              </button>
            )}
          </div>
        </div>

        <input
          type="range"
          min="0.5"
          max="2.0"
          step="0.05"
          value={speed}
          onChange={(e) => onSpeedChange(parseFloat(e.target.value))}
          className="w-full accent-gold-500"
        />

        <div className="flex justify-between text-[10px] text-mocha-400 font-mono">
          <span>0.5x (Slow)</span>
          <span>1.0x (Normal)</span>
          <span>1.5x (Fast)</span>
          <span>2.0x (Double)</span>
        </div>
      </div>

      {/* Generate Speech Button */}
      <button
        type="button"
        onClick={onGenerate}
        disabled={isGenerating || !canGenerate}
        className={`w-full py-4 px-6 rounded-xl font-bold font-display text-white text-base tracking-wide flex items-center justify-center space-x-3 transition-all duration-300 ${
          isGenerating || !canGenerate
            ? 'opacity-60 cursor-not-allowed bg-mocha-700 text-mocha-400 border border-mocha-600'
            : 'btn-gold-amber shadow-amber-glow cursor-pointer'
        }`}
      >
        {isGenerating ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin text-gold-200" />
            <span>Synthesizing Studio Audio...</span>
          </>
        ) : (
          <>
            <Sparkles className="w-5 h-5 text-gold-200" />
            <span>Generate Speech Audio</span>
          </>
        )}
      </button>
    </div>
  );
};
