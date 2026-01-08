import axios from 'axios';
import type { AuthResponse, AnalysisResult, HistoryStats } from '../types';

const API_URL = '/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  signup: async (email: string, password: string, fullName?: string): Promise<AuthResponse> => {
    const response = await api.post<AuthResponse>('/auth/signup', {
      email,
      password,
      full_name: fullName,
    });
    return response.data;
  },

  login: async (email: string, password: string): Promise<AuthResponse> => {
    const response = await api.post<AuthResponse>('/auth/login', {
      email,
      password,
    });
    return response.data;
  },

  getAnonymousToken: async (): Promise<AuthResponse> => {
    const response = await api.post<AuthResponse>('/auth/anonymous');
    return response.data;
  },
};

export const analysisAPI = {
  analyzeText: async (text: string, title?: string, url?: string): Promise<AnalysisResult> => {
    const response = await api.post<AnalysisResult>('/analyze', {
      text,
      title,
      url,
    });
    return response.data;
  },

  analyzeFile: async (file: File, title?: string): Promise<AnalysisResult> => {
    const formData = new FormData();
    formData.append('file', file);
    if (title) {
      formData.append('title', title);
    }

    const response = await api.post<AnalysisResult>('/analyze/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
};

export const historyAPI = {
  getHistory: async (limit: number = 20): Promise<HistoryStats> => {
    const response = await api.get<HistoryStats>('/history', {
      params: { limit },
    });
    return response.data;
  },

  getAnalysisDetail: async (id: number) => {
    const response = await api.get(`/history/${id}`);
    return response.data;
  },
};

export default api;
