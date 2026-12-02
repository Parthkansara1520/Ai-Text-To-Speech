import React from 'react';
import { Type, Sparkles, Trash2, Clipboard, Clock } from 'lucide-react';

interface TextEditorProps {
  text: string;
  onChange: (value: string) => void;
  maxLength?: number;
  speed: number;
}

const SAMPLE_PRESETS = [
  {
    label: "Narration",
    text: "Welcome to AI TTS Studio. Every voice synthesized here is rendered with natural human cadence, emotional depth, and studio-quality warmth."
  },
  {
    label: "Audiobook",
    text: "The golden sunset cast long, mocha-tinted shadows across the library floor. Deep in thought, she turned the fragile page, listening to the quiet rhythm of the evening breeze."
  },
  {
    label: "Tech Podcast",
    text: "In this episode, we dive into state-of-the-art neural speech synthesis and how localized on-device models are transforming interactive conversational AI."
  },
  {
    label: "Commercial",
    text: "Elevate your audio productions. Experience unmatched clarity, fluid accents, and lightning-fast vocal delivery with AI TTS Studio."
  }
];

export const TextEditor: React.FC<TextEditorProps> = ({
  text,
  onChange,
  maxLength = 5000,
  speed
}) => {
  const charCount = text.length;
  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;
  // Estimated reading time at normal ~150 words per minute adjusted for speed
  const estSeconds = wordCount > 0 ? Math.max(1, Math.round((wordCount / (150 * speed)) * 60)) : 0;

  const handlePaste = async () => {
    try {
      const clipText = await navigator.clipboard.readText();
      if (clipText) {
        onChange(text ? `${text} ${clipText}`.slice(0, maxLength) : clipText.slice(0, maxLength));
      }
    } catch {
      // Fallback if clipboard API blocked
    }
  };

  return (
    <div className="glass-panel rounded-2xl p-5 sm:p-6 transition-all duration-300 hover:border-gold-500/35">
      {/* Header Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-mocha-600/40 mb-4">
        <div className="flex items-center space-x-2 text-gold-300">
          <Type className="w-4 h-4 text-amber-400" />
          <span className="text-sm font-semibold tracking-wide">Script & Text Editor</span>
        </div>

        {/* Preset Chips */}
        <div className="flex items-center space-x-1.5 overflow-x-auto py-1 text-xs">
          <span className="text-mocha-400 hidden sm:inline mr-1 text-[11px]">Presets:</span>
          {SAMPLE_PRESETS.map((p, idx) => (
            <button
              key={idx}
              type="button"
              onClick={() => onChange(p.text)}
              className="px-2.5 py-1 rounded-md bg-mocha-700/60 hover:bg-gold-500/15 hover:text-gold-200 border border-mocha-600/60 hover:border-gold-500/40 text-[11px] font-medium text-mocha-300 transition-all whitespace-nowrap"
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      {/* Main Textarea */}
      <div className="relative">
        <textarea
          value={text}
          onChange={(e) => onChange(e.target.value.slice(0, maxLength))}
          placeholder="Enter or paste the text you want to synthesize into natural speech here..."
          rows={6}
          className="w-full bg-mocha-800/60 text-amber-50 placeholder-mocha-400/70 rounded-xl p-4 text-sm sm:text-base leading-relaxed border border-mocha-600/50 focus:border-gold-500/60 focus:ring-2 focus:ring-gold-500/20 focus:outline-none transition-all resize-y min-h-[160px]"
        />

        {/* Quick action buttons on corner */}
        <div className="absolute right-3 bottom-3 flex items-center space-x-2">
          {text && (
            <button
              type="button"
              onClick={() => onChange('')}
              className="p-1.5 rounded-lg bg-mocha-700/80 hover:bg-amber-900/60 text-mocha-300 hover:text-amber-200 border border-mocha-600/60 transition-all text-xs flex items-center space-x-1"
              title="Clear Text"
            >
              <Trash2 className="w-3.5 h-3.5" />
            </button>
          )}
          <button
            type="button"
            onClick={handlePaste}
            className="px-2.5 py-1.5 rounded-lg bg-mocha-700/80 hover:bg-mocha-600 text-mocha-300 hover:text-gold-200 border border-mocha-600/60 transition-all text-xs flex items-center space-x-1 font-medium"
            title="Paste Clipboard Content"
          >
            <Clipboard className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">Paste</span>
          </button>
        </div>
      </div>

      {/* Footer Metrics */}
      <div className="flex flex-wrap items-center justify-between text-xs text-mocha-300 mt-3 pt-2">
        <div className="flex items-center space-x-4">
          <span className="flex items-center space-x-1 text-gold-300/80">
            <Clock className="w-3.5 h-3.5 text-gold-400" />
            <span>Est. {estSeconds}s audio</span>
          </span>
          <span className="text-mocha-400">|</span>
          <span>{wordCount} {wordCount === 1 ? 'word' : 'words'}</span>
        </div>

        <div className="font-mono text-xs">
          <span className={charCount > maxLength * 0.9 ? 'text-amber-400 font-bold' : 'text-gold-300/90'}>
            {charCount.toLocaleString()}
          </span>
          <span className="text-mocha-500"> / {maxLength.toLocaleString()} chars</span>
        </div>
      </div>
    </div>
  );
};
