import React from 'react';
import { Type, Sparkles, Trash2, Clipboard, Clock, ShieldCheck } from 'lucide-react';
import { LanguageMode } from '../types';

interface TextEditorProps {
  text: string;
  onChange: (value: string) => void;
  maxLength?: number;
  speed: number;
  languageMode: LanguageMode;
}

const PRESETS_BY_LANGUAGE: Record<LanguageMode, Array<{ label: string; text: string }>> = {
  en: [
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
  ],
  gu: [
    {
      label: "સાહિત્ય",
      text: "ગુજરાતી ભાષાની મીઠાશ અને ગૌરવ અનોખા છે. સાહિત્યના રસિકો માટે આ વાણી અત્યંત મધુર અને પ્રેરણાદાયક અનુભવ પ્રદાન કરે છે."
    },
    {
      label: "વાર્તા",
      text: "એક સુંદર સવારે, નર્મદા નદીના કાંઠે પંખીઓનો કલરવ ગૂંજી રહ્યો હતો. પ્રકૃતિની શાંતિમાં જીવનનો સાચો આનંદ છુપાયેલો છે."
    },
    {
      label: "સમાચાર",
      text: "નમસ્કાર. આજના મુખ્ય સમાચાર: ડિજિટલ ટેકનોલોજી અને આર્ટિફિશિયલ ઇન્ટેલિજન્સ ક્ષેત્રે ગુજરાતે નવી ઊંચાઈઓ સર કરી છે."
    },
    {
      label: "સંવાદ",
      text: "કેમ છો, મજામાં ને? આપણે સાથે મળીને એક અદભુત નવી યાત્રા શરૂ કરીએ."
    }
  ],
  hi: [
    {
      label: "साहित्य",
      text: "साहित्य समाज का दर्पण है। वाणी की मधुरता और शब्दों की गहराई जब एक साथ मिलती हैं, तो वह सीधे हृदय को स्पर्श करती है।"
    },
    {
      label: "कहानी",
      text: "शाम ढल चुकी थी और बनारस के गंगा घाट पर घंटियों की सुरीली आवाज गूंजने लगी थी। हवा में एक अलौकिक शांति का अहसास था।"
    },
    {
      label: "समाचार",
      text: "नमस्कार। मुख्य समाचारों के साथ मैं उपस्थित हूँ: आधुनिक तकनीक और डिजिटल नवाचार से जीवन के हर क्षेत्र में नई क्रांति आ रही है।"
    },
    {
      label: "प्रेरणा",
      text: "सफलता का कोई छोटा रास्ता नहीं होता। निरंतर परिश्रम, अटूट धैर्य और सकारात्मक सोच ही हर लक्ष्य को संभव बनाते हैं।"
    }
  ]
};

const PLACEHOLDER_BY_LANGUAGE: Record<LanguageMode, string> = {
  en: "Enter or paste English text to synthesize with natural pacing, word stress, and pauses...",
  gu: "અહીં ગુજરાતી યુનિકોડ લખાણ લખો અથવા પેસ્ટ કરો (જેમ કે: નમસ્તે, કેમ છો?)...",
  hi: "यहाँ शुद्ध हिंदी देवनागरी पाठ लिखें या पेस्ट करें (जैसे: नमस्ते, आप कैसे हैं?)..."
};

export const TextEditor: React.FC<TextEditorProps> = ({
  text,
  onChange,
  maxLength = 5000,
  speed,
  languageMode = 'en',
}) => {
  const charCount = text.length;
  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;
  // Estimated reading time at normal ~150 words per minute adjusted for speed
  const estSeconds = wordCount > 0 ? Math.max(1, Math.round((wordCount / (150 * speed)) * 60)) : 0;

  const presets = PRESETS_BY_LANGUAGE[languageMode] || PRESETS_BY_LANGUAGE.en;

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
          {presets.map((p, idx) => (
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
          placeholder={PLACEHOLDER_BY_LANGUAGE[languageMode]}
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

      {/* Footer Metrics & Script Info */}
      <div className="flex flex-wrap items-center justify-between text-xs text-mocha-300 mt-3 pt-2">
        <div className="flex items-center space-x-3">
          <span className="flex items-center space-x-1 text-gold-300/80">
            <Clock className="w-3.5 h-3.5 text-gold-400" />
            <span>Est. {estSeconds}s audio</span>
          </span>
          <span className="text-mocha-400">|</span>
          <span>{wordCount} {wordCount === 1 ? 'word' : 'words'}</span>
          <span className="text-mocha-400 hidden sm:inline">|</span>
          <span className="hidden sm:inline text-gold-400/80 flex items-center space-x-1">
            <ShieldCheck className="w-3.5 h-3.5 text-gold-400 inline" />
            <span>Zero translation (Direct neural voice)</span>
          </span>
        </div>

        <div className="flex items-center space-x-2 font-mono text-[11px]">
          <span className={charCount > maxLength * 0.9 ? 'text-amber-400 font-bold' : 'text-mocha-400'}>
            {charCount.toLocaleString()} / {maxLength.toLocaleString()} chars
          </span>
        </div>
      </div>
    </div>
  );
};
