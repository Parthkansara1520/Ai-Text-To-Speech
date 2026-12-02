import React from 'react';
import { Sparkles, Mic, Sliders, Download, Zap } from 'lucide-react';

export const Hero: React.FC = () => {
  return (
    <section className="relative pt-6 pb-8 text-center px-4 max-w-4xl mx-auto">
      {/* Ambient decorative glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-48 bg-amber-600/10 rounded-full blur-3xl pointer-events-none" />

      {/* Pill tag */}
      <div className="inline-flex items-center space-x-2 px-3.5 py-1 rounded-full bg-gradient-to-r from-amber-500/15 via-gold-500/15 to-amber-500/15 border border-gold-500/30 mb-4 shadow-sm">
        <Sparkles className="w-3.5 h-3.5 text-gold-400 animate-spin" style={{ animationDuration: '6s' }} />
        <span className="text-xs font-semibold tracking-wide text-gold-200">
          Studio Edition • Multi-Engine AI Voice Suite
        </span>
      </div>

      {/* Headline */}
      <h2 className="text-3xl sm:text-4xl lg:text-5xl font-extrabold font-display tracking-tight text-white mb-3">
        Transform Text into <span className="gold-text-gradient">Natural Human Speech</span>
      </h2>

      {/* Subheading */}
      <p className="text-sm sm:text-base text-mocha-300 max-w-2xl mx-auto leading-relaxed mb-6 font-normal">
        Synthesize studio-quality voiceovers with nuanced inflections, realistic emotion, and high-fidelity streaming. Built for creators, developers, and narration.
      </p>

      {/* Feature Pills */}
      <div className="flex flex-wrap items-center justify-center gap-2.5 sm:gap-4 text-xs font-medium text-amber-100/80">
        <div className="flex items-center space-x-1.5 px-3 py-1 rounded-full bg-mocha-800/80 border border-mocha-600/50">
          <Mic className="w-3.5 h-3.5 text-gold-400" />
          <span>Natural Neural Accents</span>
        </div>
        <div className="flex items-center space-x-1.5 px-3 py-1 rounded-full bg-mocha-800/80 border border-mocha-600/50">
          <Sliders className="w-3.5 h-3.5 text-amber-400" />
          <span>0.5x - 2.0x Pitch & Pace</span>
        </div>
        <div className="flex items-center space-x-1.5 px-3 py-1 rounded-full bg-mocha-800/80 border border-mocha-600/50">
          <Download className="w-3.5 h-3.5 text-gold-400" />
          <span>Lossless Audio Export</span>
        </div>
        <div className="flex items-center space-x-1.5 px-3 py-1 rounded-full bg-mocha-800/80 border border-mocha-600/50">
          <Zap className="w-3.5 h-3.5 text-amber-400" />
          <span>Kokoro-Ready Backbone</span>
        </div>
      </div>
    </section>
  );
};
