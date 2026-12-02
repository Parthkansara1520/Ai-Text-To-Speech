export type Gender = 'Female' | 'Male' | 'Neutral';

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
