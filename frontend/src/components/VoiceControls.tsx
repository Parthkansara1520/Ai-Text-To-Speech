import React, { useMemo } from 'react';
import { Mic, Globe, Gauge, Play, Loader2, Sparkles, SlidersHorizontal, Check } from 'lucide-react';
import { Voice, TTSEngineInfo } from '../types';

interface VoiceControlsProps {
  voices: Voice[];
  selectedVoiceId: string;
  onVoiceChange: (voiceId: string) => void;
  speed: number;
  onSpeedChange: (speed: number) => void;
  currentEngine: string;
  onEngineChange: (engineId: string) => void;
  engines: TTSEngineInfo[];
  selectedLanguage: string;
  onLanguageChange: (lang: string) => void;
  onGenerate: () => void;
  isGenerating: boolean;
  canGenerate: boolean;
}

export const VoiceControls: React.FC<VoiceControlsProps> = ({
  voices,
  selectedVoiceId,
  onVoiceChange,
  speed,
  onSpeedChange,
  currentEngine,
  onEngineChange,
  engines,
  selectedLanguage,
  onLanguageChange,
  onGenerate,
  isGenerating,
  canGenerate,
}) => {
  // Extract unique languages
  const languages = useMemo(() => {
    const map = new Map<string, string>();
    voices.forEach((v) => {
      if (!map.has(v.language)) {
        map.set(v.language, v.language_name || v.language);
      }
    });
    return Array.from(map.entries()).map(([code, name]) => ({ code, name }));
  }, [voices]);

  // Filter voices by selected language
  const filteredVoices = useMemo(() => {
    if (!selectedLanguage || selectedLanguage === 'all') {
      return voices;
    }
    return voices.filter((v) => v.language === selectedLanguage);
  }, [voices, selectedLanguage]);

  return (
    <div className="glass-panel rounded-2xl p-5 sm:p-6 space-y-6">
      {/* Title */}
      <div className="flex items-center justify-between pb-3 border-b border-mocha-600/40">
        <div className="flex items-center space-x-2 text-gold-300">
          <SlidersHorizontal className="w-4 h-4 text-gold-400" />
          <span className="text-sm font-semibold tracking-wide">Voice & Delivery Controls</span>
        </div>
        <span className="text-xs text-mocha-300 font-medium">
          {filteredVoices.length} {filteredVoices.length === 1 ? 'Voice' : 'Voices'} Available
        </span>
      </div>

      {/* Grid: Engine & Language */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Engine Selection */}
        <div>
          <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300 mb-1.5">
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

        {/* Language Filter */}
        <div>
          <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300 mb-1.5 flex items-center justify-between">
            <span className="flex items-center space-x-1">
              <Globe className="w-3.5 h-3.5 text-gold-400 mr-1 inline" />
              <span>Language & Accent</span>
            </span>
          </label>
          <div className="relative">
            <select
              value={selectedLanguage}
              onChange={(e) => onLanguageChange(e.target.value)}
              className="w-full bg-mocha-800/80 text-amber-50 rounded-xl px-3.5 py-2.5 text-sm border border-mocha-600/60 focus:border-gold-500/60 focus:ring-2 focus:ring-gold-500/20 focus:outline-none appearance-none cursor-pointer pr-10 transition-all font-medium"
            >
              <option value="all" className="bg-mocha-900 text-amber-50">All Languages ({languages.length})</option>
              {languages.map((lang) => (
                <option key={lang.code} value={lang.code} className="bg-mocha-900 text-amber-50">
                  {lang.name} ({lang.code})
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
      </div>

      {/* Voice Selection Dropdown */}
      <div>
        <label className="block text-xs font-semibold uppercase tracking-wider text-mocha-300 mb-1.5 flex items-center space-x-1">
          <Mic className="w-3.5 h-3.5 text-gold-400" />
          <span>Speaker Voice Profile</span>
        </label>
        <div className="relative">
          <select
            value={selectedVoiceId}
            onChange={(e) => onVoiceChange(e.target.value)}
            className="w-full bg-mocha-800/80 text-amber-50 rounded-xl px-3.5 py-3 text-sm border border-mocha-600/60 focus:border-gold-500/60 focus:ring-2 focus:ring-gold-500/20 focus:outline-none appearance-none cursor-pointer pr-10 transition-all font-medium"
          >
                        {filteredVoices.map((v) => (
              <option key={v.id} value={v.id} className="bg-mocha-900 text-amber-50">
                {(v.name === 'DIVINE' || v.id === 'divine') ? 'DIVINE' : `${v.name} • ${v.gender} • ${v.language}`}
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
