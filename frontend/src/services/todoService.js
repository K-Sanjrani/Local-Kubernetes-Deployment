// frontend/src/services/todoService.js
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

export const todoService = {
  async getTodos() {
    const response = await api.get('/todos/');
    return response.data;
  },

  async createTodo(todoData) {
    const response = await api.post('/todos/', todoData);
    return response.data;
  },

  async updateTodo(id, todoData) {
    const response = await api.put(`/todos/${id}`, todoData);
    return response.data;
  },

  async deleteTodo(id) {
    const response = await api.delete(`/todos/${id}`);
    return response.data;
  },

  async toggleTodoCompletion(id) {
    const response = await api.patch(`/todos/${id}/toggle-complete`);
    return response.data;
  }
};