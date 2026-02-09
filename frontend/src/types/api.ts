/**
 * API Response Types
 * 
 * TypeScript interfaces matching backend Pydantic schemas
 */

// User types
export interface User {
    id: string;
    email: string;
    full_name: string | null;
    is_active: boolean;
    is_admin: boolean;
}

export interface TokenResponse {
    access_token: string;
    token_type: string;
    expires_in: number;
}

export interface LoginRequest {
    email: string;
    password: string;
}

export interface RegisterRequest {
    email: string;
    password: string;
    full_name?: string;
}

// Churn prediction types
export type RiskLevel = 'low' | 'medium' | 'high';

export interface ChurnPredictionRequest {
    external_user_id: string;
    login_frequency: number;
    feature_usage_count: number;
    support_tickets: number;
    last_login_days_ago: number;
    account_age_days: number;
    subscription_tier: 'free' | 'basic' | 'pro' | 'enterprise';
    payment_failures: number;
}

export interface ChurnPredictionResponse {
    external_user_id: string;
    churn_probability: number;
    risk_level: RiskLevel;
    confidence: number;
}

export interface BatchPredictionRequest {
    users: ChurnPredictionRequest[];
}

export interface BatchPredictionResponse {
    predictions: ChurnPredictionResponse[];
    total_processed: number;
}

// API Error response
export interface ApiError {
    success: false;
    message: string;
    error_code: string;
    details?: Record<string, any>;
}
