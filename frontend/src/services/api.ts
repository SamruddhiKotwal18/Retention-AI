/**
 * API Client Service
 * 
 * Axios-based client for backend API communication
 */

import axios, { AxiosError, AxiosInstance } from 'axios';
import type {
    User,
    TokenResponse,
    LoginRequest,
    RegisterRequest,
    ChurnPredictionRequest,
    ChurnPredictionResponse,
    BatchPredictionRequest,
    BatchPredictionResponse,
    ApiError,
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

// Create axios instance
const apiClient: AxiosInstance = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Request interceptor to add JWT token
apiClient.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem('access_token');
        if (token) {
            config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
    },
    (error) => {
        return Promise.reject(error);
    }
);

// Response interceptor for error handling
apiClient.interceptors.response.use(
    (response) => response,
    (error: AxiosError<ApiError>) => {
        if (error.response?.status === 401) {
            // Unauthorized - clear token and redirect to login
            localStorage.removeItem('access_token');
            window.location.href = '/login';
        }
        return Promise.reject(error);
    }
);

// Authentication API
export const authApi = {
    /**
     * Register a new user
     */
    register: async (data: RegisterRequest): Promise<User> => {
        const response = await apiClient.post<User>('/api/v1/auth/register', data);
        return response.data;
    },

    /**
     * Login user and receive JWT token
     */
    login: async (credentials: LoginRequest): Promise<TokenResponse> => {
        const response = await apiClient.post<TokenResponse>('/api/v1/auth/login', credentials);
        const { access_token } = response.data;

        // Store token in localStorage
        localStorage.setItem('access_token', access_token);

        return response.data;
    },

    /**
     * Get current user profile
     */
    getCurrentUser: async (): Promise<User> => {
        const response = await apiClient.get<User>('/api/v1/auth/me');
        return response.data;
    },

    /**
     * Logout user (client-side token removal)
     */
    logout: (): void => {
        localStorage.removeItem('access_token');
    },
};

// Prediction API
export const predictionApi = {
    /**
     * Predict churn for single user
     */
    predictChurn: async (data: ChurnPredictionRequest): Promise<ChurnPredictionResponse> => {
        const response = await apiClient.post<ChurnPredictionResponse>(
            '/api/v1/predict/churn',
            data
        );
        return response.data;
    },

    /**
     * Batch predict churn for multiple users
     */
    predictBatch: async (data: BatchPredictionRequest): Promise<BatchPredictionResponse> => {
        const response = await apiClient.post<BatchPredictionResponse>(
            '/api/v1/predict/churn/batch',
            data
        );
        return response.data;
    },
};

// Health check API
export const healthApi = {
    /**
     * Check API health status
     */
    check: async (): Promise<{ status: string; environment: string; model_loaded: boolean }> => {
        const response = await apiClient.get('/health');
        return response.data;
    },
};

export default apiClient;
