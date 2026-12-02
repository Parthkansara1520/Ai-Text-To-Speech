import React from 'react';
import { X, Cpu, CheckCircle2, AlertTriangle, Terminal, Sparkles } from 'lucide-react';
import { TTSEngineInfo } from '../types';

interface EngineStatusModalProps {
  isOpen: boolean;
  onClose: () => void;
  engines: TTSEngineInfo[];
  currentEngine: string;
  onSelectEngine: (id: string) => void;
}

export const EngineStatusModal: React.FC<EngineStatusModalProps> = ({
  isOpen,
  onClose,
  engines,
  currentEngine,
  onSelectEngine,
}) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/75 backdrop-blur-sm animate-in fade-in">
      <div className="glass-panel w-full max-w-2xl rounded-2xl border-gold-500/30 p-6 sm:p-7 shadow-2xl space-y-6">
        {/* Header */}
        <div className="flex items-center justify-between pb-3 border-b border-mocha-600/50">
          <div className="flex items-center space-x-2.5">
            <div className="w-9 h-9 rounded-xl bg-gold-500/15 border border-gold-500/30 flex items-center justify-center">
              <Cpu className="w-5 h-5 text-gold-400" />
            </div>
            <div>
              <h3 className="text-base font-bold font-display text-white">
                TTS Engines & Architecture
              </h3>
              <p className="text-xs text-mocha-300">
                Plug-and-play synthesis engines. Switch between Neural, Local Desktop, and Kokoro.
              </p>
            </div>
          </div>

          <button
            onClick={onClose}
            className="p-1.5 rounded-lg bg-mocha-800 text-mocha-300 hover:text-white border border-mocha-600/50 transition-colors"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Engine Cards List */}
        <div className="space-y-3 max-h-[60vh] overflow-y-auto pr-1">
          {engines.map((eng) => {
            const isSelected = eng.id === currentEngine;
            return (
              <div
                key={eng.id}
                onClick={() => {
                  onSelectEngine(eng.id);
                }}
                className={`p-4 rounded-xl border transition-all cursor-pointer ${
                  isSelected
                    ? 'bg-mocha-800/90 border-gold-500/60 shadow-gold-glow'
                    : 'bg-mocha-800/40 border-mocha-600/40 hover:border-gold-500/30 hover:bg-mocha-800/70'
                }`}
              >
                <div className="flex items-start justify-between gap-3 mb-2">
                  <div className="flex items-center space-x-2">
                    <span className="text-sm font-bold text-white font-display">
                      {eng.display_name}
                    </span>
                    {eng.is_default && (
                      <span className="text-[10px] font-semibold px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/30">
                        Default
                      </span>
                    )}
                    {isSelected && (
                      <span className="text-[10px] font-semibold px-2 py-0.5 rounded bg-gold-500/20 text-gold-300 border border-gold-500/30">
                        Active
                      </span>
                    )}
                  </div>

                  <div className="flex items-center space-x-1.5 text-xs font-medium">
                    {eng.available ? (
                      <span className="flex items-center space-x-1 text-emerald-400">
                        <CheckCircle2 className="w-3.5 h-3.5" />
                        <span>Ready</span>
                      </span>
                    ) : (
                      <span className="flex items-center space-x-1 text-amber-400">
                        <AlertTriangle className="w-3.5 h-3.5" />
                        <span>Needs Setup</span>
                      </span>
                    )}
                  </div>
                </div>

                <p className="text-xs text-mocha-300 mb-2 leading-relaxed">
                  {eng.description}
                </p>

                {/* Status / Instructions */}
                <div className="bg-mocha-900/80 rounded-lg p-2.5 text-xs font-mono border border-mocha-700/50 text-amber-100/90 flex items-start space-x-2">
                  <Terminal className="w-3.5 h-3.5 text-gold-400 flex-shrink-0 mt-0.5" />
                  <span className="break-all">{eng.status_message}</span>
                </div>
              </div>
            );
          })}
        </div>

        {/* Kokoro Integration Guidance Box */}
        <div className="bg-gradient-to-r from-amber-500/10 via-gold-500/10 to-amber-500/10 rounded-xl p-4 border border-gold-500/25">
          <div className="flex items-center space-x-2 text-xs font-bold text-gold-300 mb-1">
            <Sparkles className="w-4 h-4 text-amber-400" />
            <span>Kokoro TTS Integration Ready</span>
          </div>
          <p className="text-xs text-mocha-300 leading-relaxed">
            The backend speech service is architected to seamlessly connect Kokoro 82M open-weights. Whenever you wish to run Kokoro locally, install <code className="text-gold-200 bg-mocha-900 px-1 py-0.5 rounded">kokoro-onnx</code> and place <code className="text-gold-200 bg-mocha-900 px-1 py-0.5 rounded">kokoro-v0_19.onnx</code> in <code className="text-gold-200 bg-mocha-900 px-1 py-0.5 rounded">backend/models/</code>.
          </p>
        </div>

        {/* Footer */}
        <div className="flex justify-end pt-2">
          <button
            type="button"
            onClick={onClose}
            className="px-5 py-2 rounded-xl bg-mocha-700 hover:bg-mocha-600 text-xs font-semibold text-white transition-colors"
          >
            Close Settings
          </button>
        </div>
      </div>
    </div>
  );
};
