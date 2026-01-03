import axios, { AxiosInstance } from 'axios';

class ApiService {
  private api: AxiosInstance;
  private token: string | null = null;

  constructor() {
    this.api = axios.create({
      baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add request interceptor to include token
    this.api.interceptors.request.use(
      (config) => {
        if (this.token) {
          config.headers.Authorization = `Bearer ${this.token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Add response interceptor to handle token expiration
    this.api.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          // Clear token if unauthorized
          this.clearToken();
        }
        return Promise.reject(error);
      }
    );
  }

  setToken(token: string) {
    this.token = token;
  }

  clearToken() {
    this.token = null;
  }

  // Auth endpoints
  async signup(email: string, password: string) {
    const response = await this.api.post('/api/auth/signup', { email, password });
    return response.data;
  }

  async signin(email: string, password: string) {
    const response = await this.api.post('/api/auth/signin', { email, password });
    return response.data;
  }

  async signout() {
    const response = await this.api.post('/api/auth/signout');
    this.clearToken();
    return response.data;
  }

  async getCurrentUser() {
    try {
      const response = await this.api.get('/api/auth/me');
      return response.data;
    } catch (error) {
      console.error('Error fetching current user:', error);
      throw error;
    }
  }

  // Todo endpoints
  async getTodos() {
    const response = await this.api.get('/api/todos');
    return response.data;
  }

  async createTodo(title: string, description?: string, completed: boolean = false) {
    const response = await this.api.post('/api/todos', { title, description, completed });
    return response.data;
  }

  async getTodo(id: number) {
    const response = await this.api.get(`/api/todos/${id}`);
    return response.data;
  }

  async updateTodo(id: number, updates: { title?: string; description?: string; completed?: boolean }) {
    const response = await this.api.put(`/api/todos/${id}`, updates);
    return response.data;
  }

  async toggleTodoComplete(id: number, completed: boolean) {
    const response = await this.api.patch(`/api/todos/${id}/complete`, { completed });
    return response.data;
  }

  async deleteTodo(id: number) {
    const response = await this.api.delete(`/api/todos/${id}`);
    return response.data;
  }
}

export default new ApiService();