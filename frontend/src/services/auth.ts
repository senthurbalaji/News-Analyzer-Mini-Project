import { authAPI } from './api';
import type { User } from '../types';

export const authService = {
  getCurrentUser(): User | null {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      try {
        return JSON.parse(userStr);
      } catch {
        return null;
      }
    }
    return null;
  },

  getToken(): string | null {
    return localStorage.getItem('token');
  },

  isAuthenticated(): boolean {
    return !!this.getToken();
  },

  async login(email: string, password: string) {
    const response = await authAPI.login(email, password);
    localStorage.setItem('token', response.access_token);
    localStorage.setItem('user', JSON.stringify(response.user));
    return response;
  },

  async signup(email: string, password: string, fullName?: string) {
    const response = await authAPI.signup(email, password, fullName);
    localStorage.setItem('token', response.access_token);
    localStorage.setItem('user', JSON.stringify(response.user));
    return response;
  },

  async loginAnonymous() {
    const response = await authAPI.getAnonymousToken();
    localStorage.setItem('token', response.access_token);
    localStorage.setItem('user', JSON.stringify(response.user));
    localStorage.setItem('isAnonymous', 'true');
    return response;
  },

  logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    localStorage.removeItem('isAnonymous');
  },

  isAnonymous(): boolean {
    return localStorage.getItem('isAnonymous') === 'true';
  },
};
