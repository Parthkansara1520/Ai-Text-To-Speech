import React from 'react';
import { Volume2, Sparkles, Cpu, CheckCircle2, AlertTriangle } from 'lucide-react';
import { TTSEngineInfo } from '../types';

interface HeaderProps {
  currentEngine: string;
  engines: TTSEngineInfo[];
  onOpenEngineModal: () => void;
}

export const Header: React.FC<HeaderProps> = ({ currentEngine, engines, onOpenEngineModal }) => {
  const activeEngineObj = engines.find(e => e.id === currentEngine);

  return (
    <header className="sticky top-0 z-40 w-full border-b border-mocha-600/40 bg-mocha-900/80 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
        {/* Brand */}
        <div className="flex items-center space-x-3.5">
          <div className="relative group">
            <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-amber-500 via-mocha-700 to-gold-500 p-[1px] shadow-gold-glow">
              <div className="w-full h-full bg-mocha-900 rounded-[11px] flex items-center justify-center">
                <Volume2 className="w-5 h-5 text-gold-400 group-hover:scale-110 transition-transform duration-300" />
              </div>
            </div>
            <div className="absolute -top-1 -right-1 w-3 h-3 bg-amber-500 rounded-full border-2 border-mocha-900 animate-pulse" />
          </div>

          <div>
            <div className="flex items-center space-x-2">
              <h1 className="text-xl font-bold font-display tracking-tight text-white">
                AI TTS <span className="gold-text-gradient">Studio</span>
              </h1>
              <span className="text-[10px] font-semibold uppercase tracking-wider px-2 py-0.5 rounded-full bg-gold-500/10 text-gold-400 border border-gold-500/25">
                Pro
              </span>
            </div>
            <p className="text-xs text-mocha-300 font-medium">Neural Voice Synthesis Platform</p>
          </div>
        </div>

        {/* Engine Status & Badges */}
        <div className="flex items-center space-x-3">
          <button
            onClick={onOpenEngineModal}
            className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-mocha-800/90 hover:bg-mocha-700/80 border border-gold-500/20 text-xs font-medium text-amber-100 transition-all shadow-sm group"
            title="Configure Speech Synthesis Engines"
          >
            <Cpu className="w-3.5 h-3.5 text-gold-400 group-hover:rotate-45 transition-transform" />
            <span className="hidden sm:inline">Engine:</span>
            <span className="font-semibold text-gold-300">{activeEngineObj?.display_name.split('(')[0] || 'Neural Engine'}</span>
            {activeEngineObj?.available ? (
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            ) : (
              <AlertTriangle className="w-3 h-3 text-amber-400" />
            )}
          </button>

          <div className="hidden md:flex items-center space-x-1.5 px-3 py-1.5 rounded-lg bg-mocha-800/50 border border-mocha-600/40 text-xs text-mocha-300">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
            <span>FastAPI Backend Connected</span>
          </div>
        </div>
      </div>
    </header>
  );
};
