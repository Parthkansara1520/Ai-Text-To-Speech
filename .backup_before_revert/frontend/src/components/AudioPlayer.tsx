import React, { useState, useRef, useEffect } from 'react';
import {
  Play,
  Pause,
  RotateCcw,
  Volume2,
  VolumeX,
  Volume1,
  Download,
  Music,
  CheckCircle,
  FileAudio,
  Sparkles
} from 'lucide-react';
import { GenerationResponse } from '../types';

interface AudioPlayerProps {
  generation: GenerationResponse | null;
}

export const AudioPlayer: React.FC<AudioPlayerProps> = ({ generation }) => {
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const [isPlaying, setIsPlaying] = useState<boolean>(false);
  const [currentTime, setCurrentTime] = useState<number>(0);
  const [duration, setDuration] = useState<number>(0);
  const [volume, setVolume] = useState<number>(1.0);
  const [isMuted, setIsMuted] = useState<boolean>(false);
  const [isLoaded, setIsLoaded] = useState<boolean>(false);

  // When a new generation arrives, reset audio element and autoplay
  useEffect(() => {
    if (generation?.audio_url) {
      setCurrentTime(0);
      setIsPlaying(false);
      setIsLoaded(false);

      if (audioRef.current) {
        audioRef.current.load();
      }
    }
  }, [generation?.audio_url]);

  const togglePlay = () => {
    if (!audioRef.current) return;
    if (isPlaying) {
      audioRef.current.pause();
      setIsPlaying(false);
    } else {
      audioRef.current.play().then(() => {
        setIsPlaying(true);
      }).catch((err) => {
        console.error("Playback error:", err);
      });
    }
  };

  const restartAudio = () => {
    if (!audioRef.current) return;
    audioRef.current.currentTime = 0;
    setCurrentTime(0);
    audioRef.current.play().then(() => setIsPlaying(true));
  };

  const handleTimeUpdate = () => {
    if (!audioRef.current) return;
    setCurrentTime(audioRef.current.currentTime);
  };

  const handleLoadedMetadata = () => {
    if (!audioRef.current) return;
    setDuration(audioRef.current.duration || 0);
    setIsLoaded(true);
  };

  const handleSeek = (e: React.ChangeEvent<HTMLInputElement>) => {
    const targetTime = parseFloat(e.target.value);
    setCurrentTime(targetTime);
    if (audioRef.current) {
      audioRef.current.currentTime = targetTime;
    }
  };

  const handleVolumeChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newVol = parseFloat(e.target.value);
    setVolume(newVol);
    setIsMuted(newVol === 0);
    if (audioRef.current) {
      audioRef.current.volume = newVol;
    }
  };

  const toggleMute = () => {
    if (!audioRef.current) return;
    if (isMuted) {
      audioRef.current.volume = volume || 0.8;
      setIsMuted(false);
    } else {
      audioRef.current.volume = 0;
      setIsMuted(true);
    }
  };

  const handleEnded = () => {
    setIsPlaying(false);
    setCurrentTime(0);
  };

  const formatTime = (secs: number) => {
    if (isNaN(secs) || secs < 0) return '0:00';
    const m = Math.floor(secs / 60);
    const s = Math.floor(secs % 60);
    return `${m}:${s < 10 ? '0' : ''}${s}`;
  };

  // If no audio has been generated yet, render helpful, high-end Empty State
  if (!generation) {
    return (
      <div className="glass-panel rounded-2xl p-8 sm:p-12 text-center border-dashed border-mocha-600/60 transition-all flex flex-col items-center justify-center min-h-[260px]">
        <div className="w-16 h-16 rounded-2xl bg-gradient-to-br from-mocha-800 to-mocha-700 border border-gold-500/20 flex items-center justify-center mb-4 shadow-inner">
          <Music className="w-8 h-8 text-gold-400/60" />
        </div>
        <h3 className="text-lg font-bold font-display text-white mb-1.5">
          Studio Audio Master Ready
        </h3>
        <p className="text-xs sm:text-sm text-mocha-300 max-w-md mx-auto leading-relaxed">
          Type or paste your script in the editor above, select a neural voice, and click <span className="text-gold-300 font-semibold">Generate Speech</span>. Your synthesized master track will appear here with instant browser playback and downloads.
        </p>
      </div>
    );
  }

  const formatSize = (bytes: number) => {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  };

  return (
    <div className="glass-panel rounded-2xl p-6 sm:p-7 border-gold-500/30 shadow-studio-card space-y-6 transition-all duration-300">
      {/* Hidden native audio element */}
      <audio
        ref={audioRef}
        src={generation.audio_url}
        onTimeUpdate={handleTimeUpdate}
        onLoadedMetadata={handleLoadedMetadata}
        onEnded={handleEnded}
        preload="auto"
      />

      {/* Header Info */}
      <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-mocha-600/40">
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-amber-500/20 to-gold-500/20 border border-gold-500/30 flex items-center justify-center">
            <FileAudio className="w-5 h-5 text-gold-400" />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <span className="text-sm font-bold text-white font-display">
                {generation.filename}
              </span>
              <span className="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-gold-500/15 text-gold-300 border border-gold-500/30">
                {generation.format.toUpperCase()}
              </span>
              {generation.language && (
                <span className="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-amber-500/15 text-amber-300 border border-amber-500/30">
                  {generation.language === 'gu' ? '🇮🇳 ગુજરાતી' : generation.language === 'hi' ? '🇮🇳 हिंदी' : '🇬🇧 English'}
                </span>
              )}
            </div>
            <p className="text-xs text-mocha-300">
              Voice: <span className="text-gold-300 font-medium">{generation.voice}</span> • Speed: {generation.speed}x • Size: {formatSize(generation.file_size)}
            </p>
          </div>
        </div>

        {/* Download Button */}
        <a
          href={generation.audio_url}
          download={generation.filename}
          className="flex items-center space-x-2 px-4 py-2 rounded-xl bg-mocha-700/80 hover:bg-gold-500/20 border border-gold-500/30 text-xs font-semibold text-gold-200 hover:text-white transition-all shadow-sm hover:shadow-gold-glow"
        >
          <Download className="w-4 h-4 text-gold-400" />
          <span>Download Audio</span>
        </a>
      </div>

      {/* Waveform Visualizer simulation */}
      <div className="flex items-center justify-center space-x-1.5 h-12 bg-mocha-900/60 rounded-xl px-4 border border-mocha-700/50">
        {Array.from({ length: 32 }).map((_, i) => {
          const progressRatio = duration > 0 ? currentTime / duration : 0;
          const barRatio = i / 32;
          const isPassed = barRatio <= progressRatio;
          return (
            <div
              key={i}
              className={`w-1 rounded-full transition-all duration-150 ${
                isPassed ? 'bg-gradient-to-t from-amber-500 to-gold-400' : 'bg-mocha-600/60'
              } ${isPlaying ? 'wave-bar' : 'h-2'}`}
              style={{
                animationDelay: `${(i % 8) * 0.15}s`,
                height: isPlaying ? undefined : `${Math.max(4, (Math.sin(i * 0.4) + 1.2) * 10)}px`
              }}
            />
          );
        })}
      </div>

      {/* Progress Seeker */}
      <div className="space-y-1.5">
        <div className="relative">
          <input
            type="range"
            min="0"
            max={duration || 100}
            step="0.01"
            value={currentTime}
            onChange={handleSeek}
            className="w-full accent-gold-500 cursor-pointer"
          />
        </div>
        <div className="flex justify-between text-xs font-mono text-mocha-300">
          <span>{formatTime(currentTime)}</span>
          <span>{formatTime(duration)}</span>
        </div>
      </div>

      {/* Player Controls & Volume */}
      <div className="flex flex-wrap items-center justify-between gap-4 pt-1">
        {/* Playback Buttons */}
        <div className="flex items-center space-x-3">
          <button
            type="button"
            onClick={restartAudio}
            className="p-2.5 rounded-xl bg-mocha-800/80 hover:bg-mocha-700 border border-mocha-600/60 text-mocha-300 hover:text-gold-300 transition-all"
            title="Restart from beginning"
          >
            <RotateCcw className="w-4 h-4" />
          </button>

          <button
            type="button"
            onClick={togglePlay}
            className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-amber-500 via-amber-600 to-gold-500 flex items-center justify-center text-white shadow-amber-glow hover:scale-105 active:scale-95 transition-all duration-200"
            title={isPlaying ? "Pause" : "Play"}
          >
            {isPlaying ? (
              <Pause className="w-6 h-6 fill-current" />
            ) : (
              <Play className="w-6 h-6 fill-current translate-x-0.5" />
            )}
          </button>
        </div>

        {/* Volume Controls */}
        <div className="flex items-center space-x-3 bg-mocha-850/60 rounded-xl px-3.5 py-2 border border-mocha-700/50">
          <button
            type="button"
            onClick={toggleMute}
            className="text-mocha-300 hover:text-gold-300 transition-colors"
            title={isMuted ? "Unmute" : "Mute"}
          >
            {isMuted || volume === 0 ? (
              <VolumeX className="w-4 h-4 text-amber-400" />
            ) : volume < 0.5 ? (
              <Volume1 className="w-4 h-4 text-gold-400" />
            ) : (
              <Volume2 className="w-4 h-4 text-gold-400" />
            )}
          </button>

          <input
            type="range"
            min="0"
            max="1"
            step="0.05"
            value={isMuted ? 0 : volume}
            onChange={handleVolumeChange}
            className="w-20 sm:w-28 accent-gold-500 cursor-pointer"
          />

          <span className="text-[11px] font-mono text-mocha-300 w-8 text-right">
            {isMuted ? '0%' : `${Math.round(volume * 100)}%`}
          </span>
        </div>
      </div>
    </div>
  );
};
