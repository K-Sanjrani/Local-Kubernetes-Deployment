// frontend/src/services/authService.js
import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Refresh token if unauthorized
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      // Clear token and redirect to login
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authService = {
  async register(userData) {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },

  async login(email, password) {
    const response = await api.post('/auth/login', {
      email,
      password
    });
    return response.data;
  },

  async getCurrentUser() {
    // This would typically be a separate endpoint to get user info
    // For now, we'll return a mock user based on the stored token
    const token = localStorage.getItem('token');
    if (!token) {
      throw new Error('No token found');
    }

    // Decode the token to get user info (in a real app, you'd have a dedicated endpoint)
    try {
      const payload = JSON.parse(atob(token.split('.')[1]));
      return {
        id: payload.sub, // In a real app, this would come from a user endpoint
        email: payload.sub
      };
    } catch (error) {
      throw new Error('Failed to decode token');
    }
  },

  logout() {
    localStorage.removeItem('token');
  }
};