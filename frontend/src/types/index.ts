export interface User {
  id: number;
  email: string;
  full_name?: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface AnalysisResult {
  id: number;
  label: 'fake' | 'real';
  confidence_score: number;
  summary: string;
  explanation: string;
  entities: Entity[];
  sentiment: string;
  source_info: SourceInfo;
  input_type: string;
}

export interface Entity {
  word: string;
  type: string;
  score: number;
}

export interface SourceInfo {
  status: string;
  notes: string;
}

export interface AnalysisHistoryItem {
  id: number;
  title: string | null;
  input_type: string;
  label: 'fake' | 'real';
  confidence_score: number;
  created_at: string;
}

export interface HistoryStats {
  total_analyses: number;
  fake_count: number;
  real_count: number;
  recent_analyses: AnalysisHistoryItem[];
}
