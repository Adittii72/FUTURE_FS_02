import axios from 'axios';
import { API_BASE_URL } from '../config';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    // Don't retry login or register requests
    if (originalRequest.url?.includes('/login/') || originalRequest.url?.includes('/register/')) {
      return Promise.reject(error);
    }

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refresh = localStorage.getItem('refresh');
        
        // If no refresh token, just redirect to login
        if (!refresh) {
          localStorage.clear();
          window.location.href = '/login';
          return Promise.reject(error);
        }

        const response = await axios.post(`${API_BASE_URL}/accounts/token/refresh/`, {
          refresh,
        });

        const { access } = response.data;
        localStorage.setItem('token', access);

        originalRequest.headers.Authorization = `Bearer ${access}`;
        return api(originalRequest);
      } catch (refreshError) {
        // Clear all auth data and redirect to login
        localStorage.removeItem('token');
        localStorage.removeItem('refresh');
        localStorage.removeItem('user');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

export const authService = {
  login: async (email, password) => {
    const response = await api.post('/accounts/login/', { email, password });
    return response.data;
  },

  register: async (userData) => {
    const response = await api.post('/accounts/register/', userData);
    return response.data;
  },

  logout: async () => {
    const refresh = localStorage.getItem('refresh');
    await api.post('/accounts/logout/', { refresh });
  },
};

export const productService = {
  getAll: async (params = {}) => {
    const response = await api.get('/products/', { params });
    return response.data;
  },

  getById: async (id) => {
    const response = await api.get(`/products/${id}/`);
    return response.data;
  },

  getFeatured: async () => {
    const response = await api.get('/products/featured/');
    return response.data;
  },

  getRelated: async (id) => {
    const response = await api.get(`/products/${id}/related/`);
    return response.data;
  },

  searchSuggestions: async (query) => {
    const response = await api.get('/products/search-suggestions/', { params: { q: query } });
    return response.data;
  },

  checkStock: async (productId, size, color) => {
    const response = await api.get('/products/stock-check/', {
      params: { product_id: productId, size, color }
    });
    return response.data;
  },
};

export const cartService = {
  get: async () => {
    const response = await api.get('/cart/');
    return response.data;
  },

  add: async (productId, quantity = 1) => {
    const response = await api.post('/cart/add/', { product_id: productId, quantity });
    return response.data;
  },

  update: async (itemId, quantity) => {
    const response = await api.patch(`/cart/${itemId}/`, { quantity });
    return response.data;
  },

  remove: async (itemId) => {
    await api.delete(`/cart/${itemId}/`);
  },

  clear: async () => {
    await api.delete('/cart/clear/');
  },
};

export const wishlistService = {
  get: async () => {
    const response = await api.get('/wishlist/');
    return response.data;
  },

  add: async (productId) => {
    const response = await api.post('/wishlist/add/', { product_id: productId });
    return response.data;
  },

  remove: async (productId) => {
    await api.delete(`/wishlist/${productId}/`);
  },
};

export const orderService = {
  create: async (orderData) => {
    const response = await api.post('/orders/', orderData);
    return response.data;
  },

  getAll: async () => {
    const response = await api.get('/orders/');
    return response.data;
  },

  getById: async (id) => {
    const response = await api.get(`/orders/${id}/`);
    return response.data;
  },
};

export default api;
