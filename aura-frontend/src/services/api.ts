import axios from 'axios';

const api = axios.create({
  baseURL: 'https://api.auralng.com', // This will be replaced by environment variable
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

export default api;
