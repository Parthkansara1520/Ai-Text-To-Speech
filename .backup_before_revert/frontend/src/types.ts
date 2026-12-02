export type Gender = 'Female' | 'Male' | 'Neutral';

export type LanguageMode = 'en' | 'gu' | 'hi';

export interface LanguageModeConfig {
  id: LanguageMode;
  label: string;
  nativeLabel: string;
  badge: string;
  flag: string;
  description: string;
  defaultVoice: string;
}

export interface Voice {
  id: string;
  name: string;
  gender: Gender;
  language: string;
  language_name: string;
  engine?: string;
}

export interface TTSEngineInfo {
  id: string;
  display_name: string;
  description: string;
  available: boolean;
  status_message: string;
  is_default: boolean;
}

export interface SystemStatus {
  status: string;
  app_name: string;
  version: string;
  default_engine: string;
  language_modes?: LanguageModeConfig[];
  engines: TTSEngineInfo[];
  audio_storage_path: string;
}

export interface GenerationResponse {
  success: boolean;
  audio_url: string;
  filename: string;
  format: string;
  file_size: number;
  engine: string;
  voice: string;
  language?: string;
  speed: number;
  characters: number;
  note?: string;
}

export interface ToastMessage {
  id: string;
  type: 'success' | 'error' | 'info';
  title: string;
  message: string;
}
