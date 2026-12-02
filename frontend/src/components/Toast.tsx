import React, { useEffect } from 'react';
import { CheckCircle2, AlertCircle, Info, X } from 'lucide-react';
import { ToastMessage } from '../types';

interface ToastProps {
  toasts: ToastMessage[];
  onDismiss: (id: string) => void;
}

export const Toast: React.FC<ToastProps> = ({ toasts, onDismiss }) => {
  useEffect(() => {
    if (toasts.length === 0) return;
    const timer = setTimeout(() => {
      onDismiss(toasts[0].id);
    }, 6000);
    return () => clearTimeout(timer);
  }, [toasts, onDismiss]);

  if (toasts.length === 0) return null;

  return (
    <div className="fixed bottom-6 right-6 z-50 flex flex-col space-y-3 max-w-md w-full px-4 pointer-events-none">
      {toasts.map((t) => {
        const isSuccess = t.type === 'success';
        const isError = t.type === 'error';

        return (
          <div
            key={t.id}
            className={`pointer-events-auto rounded-xl p-4 shadow-2xl border backdrop-blur-lg flex items-start space-x-3.5 transition-all duration-300 animate-in fade-in slide-in-from-bottom-5 ${
              isSuccess
                ? 'bg-mocha-800/95 border-emerald-500/40 text-emerald-100 shadow-emerald-950/40'
                : isError
                ? 'bg-mocha-800/95 border-amber-500/50 text-amber-100 shadow-amber-950/50'
                : 'bg-mocha-800/95 border-gold-500/40 text-gold-100 shadow-gold-950/40'
            }`}
          >
            <div className="flex-shrink-0 mt-0.5">
              {isSuccess && <CheckCircle2 className="w-5 h-5 text-emerald-400" />}
              {isError && <AlertCircle className="w-5 h-5 text-amber-400" />}
              {!isSuccess && !isError && <Info className="w-5 h-5 text-gold-400" />}
            </div>

            <div className="flex-1 min-w-0">
              <h4 className="text-xs font-bold uppercase tracking-wider text-white">
                {t.title}
              </h4>
              <p className="text-xs text-mocha-200 mt-0.5 leading-relaxed break-words font-medium">
                {t.message}
              </p>
            </div>

            <button
              type="button"
              onClick={() => onDismiss(t.id)}
              className="flex-shrink-0 text-mocha-400 hover:text-white p-1 rounded-lg transition-colors"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        );
      })}
    </div>
  );
};
