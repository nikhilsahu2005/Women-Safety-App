import axios from 'axios';

const API_ORIGIN = (import.meta.env.VITE_API_URL || 'http://localhost:4005').replace(/\/$/, '');
const API_URL = API_ORIGIN.endsWith('/api') ? API_ORIGIN : `${API_ORIGIN}/api`;

const api = axios.create({
  baseURL: API_URL,
  withCredentials: true,
  headers: { 'Content-Type': 'application/json' },
});

let csrfToken = null;
export const setCsrfToken = (t) => { csrfToken = t; };
export const getCsrfToken = () => csrfToken;

api.interceptors.request.use((config) => {
  if (csrfToken && !['get', 'head', 'options'].includes((config.method || 'get').toLowerCase())) {
    config.headers['X-CSRF-Token'] = csrfToken;
  }
  return config;
});

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response && err.response.status === 401) {
      // leave handling to context
    }
    return Promise.reject(err);
  }
);

export default api;
