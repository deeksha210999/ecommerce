/**
 * API Service
 * Centralized API configuration and HTTP client
 */

const API_BASE_URL = 'http://localhost:8000';

/**
 * Get authorization headers
 */
const getAuthHeaders = () => {
  const token = localStorage.getItem('token');
  return token ? { Authorization: `Bearer ${token}` } : {};
};

/**
 * Handle API response
 */
const handleResponse = async (response) => {
  const data = await response.json();
  
  if (!response.ok) {
    throw new Error(data.detail || 'Something went wrong');
  }
  
  return data;
};

/**
 * Make API request
 */
const request = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const config = {
    ...options,
    headers: {
      ...getAuthHeaders(),
      ...options.headers,
    },
  };
  
  // Add Content-Type for JSON requests (not FormData)
  if (options.body && !(options.body instanceof FormData)) {
    config.headers['Content-Type'] = 'application/json';
    config.body = JSON.stringify(options.body);
  }
  
  const response = await fetch(url, config);
  return handleResponse(response);
};

// Auth API
export const authAPI = {
  signup: (data) => request('/auth/signup', { method: 'POST', body: data }),
  login: (data) => request('/auth/login', { method: 'POST', body: data }),
};

// Categories API
export const categoriesAPI = {
  getAll: () => request('/categories'),
  create: (data) => request('/categories', { method: 'POST', body: data }),
  update: (id, data) => request(`/categories/${id}`, { method: 'PUT', body: data }),
  delete: (id) => request(`/categories/${id}`, { method: 'DELETE' }),
};

// Products API
export const productsAPI = {
  getById: (id) => request(`/products/${id}`),
  getByCategory: (categoryId, page = 1, perPage = 12) => 
    request(`/categories/${categoryId}/products?page=${page}&per_page=${perPage}`),
  create: (formData) => request('/products', { 
    method: 'POST', 
    body: formData 
  }),
  update: (id, formData) => request(`/products/${id}`, { 
    method: 'PUT', 
    body: formData 
  }),
  delete: (id) => request(`/products/${id}`, { method: 'DELETE' }),
};

// Cart API
export const cartAPI = {
  get: () => request('/cart'),
  add: (data) => request('/cart/add', { method: 'POST', body: data }),
  update: (data) => request('/cart/update', { method: 'PUT', body: data }),
  remove: (itemId) => request(`/cart/remove/${itemId}`, { method: 'DELETE' }),
};

// Orders API
export const ordersAPI = {
  checkout: (data) => request('/orders/checkout', { method: 'POST', body: data }),
  getMyOrders: (page = 1, perPage = 10) => 
    request(`/orders/my-orders?page=${page}&per_page=${perPage}`),
  getAll: (page = 1, perPage = 20, status = '') => {
    let url = `/orders/all?page=${page}&per_page=${perPage}`;
    if (status) url += `&status=${status}`;
    return request(url);
  },
  updateStatus: (id, status) => 
    request(`/orders/${id}/status`, { method: 'PUT', body: { status } }),
};

export default {
  auth: authAPI,
  categories: categoriesAPI,
  products: productsAPI,
  cart: cartAPI,
  orders: ordersAPI,
};

