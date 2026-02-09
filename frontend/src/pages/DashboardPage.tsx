/**
 * Dashboard Page
 * 
 * Main dashboard with churn prediction interface
 */

import { useState } from 'react';
import { useAuth } from '../contexts';
import { predictionApi } from '../services';
import type { ChurnPredictionRequest, ChurnPredictionResponse } from '../types';

export const DashboardPage = () => {
    const { user, logout } = useAuth();
    const [formData, setFormData] = useState<ChurnPredictionRequest>({
        external_user_id: '',
        login_frequency: 0,
        feature_usage_count: 0,
        support_tickets: 0,
        last_login_days_ago: 0,
        account_age_days: 0,
        subscription_tier: 'free',
        payment_failures: 0,
    });
    const [prediction, setPrediction] = useState<ChurnPredictionResponse | null>(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string>('');

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setIsLoading(true);

        try {
            const result = await predictionApi.predictChurn(formData);
            setPrediction(result);
        } catch (err: any) {
            setError(err.response?.data?.message || 'Prediction failed. Please try again.');
        } finally {
            setIsLoading(false);
        }
    };

    const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
        const value = e.target.type === 'number' ? parseFloat(e.target.value) : e.target.value;
        setFormData({
            ...formData,
            [e.target.name]: value,
        });
    };

    const getRiskColor = (riskLevel: string) => {
        switch (riskLevel) {
            case 'low':
                return 'text-green-600 bg-green-50 border-green-200';
            case 'medium':
                return 'text-yellow-600 bg-yellow-50 border-yellow-200';
            case 'high':
                return 'text-red-600 bg-red-50 border-red-200';
            default:
                return 'text-gray-600 bg-gray-50 border-gray-200';
        }
    };

    return (
        <div className="min-h-screen bg-gray-50">
            {/* Header */}
            <header className="bg-white shadow-sm">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
                    <div className="flex justify-between items-center">
                        <div>
                            <h1 className="text-2xl font-bold text-gray-900">RetentionAI Dashboard</h1>
                            <p className="text-sm text-gray-600">Welcome, {user?.full_name || user?.email}</p>
                        </div>
                        <button
                            onClick={logout}
                            className="px-4 py-2 text-sm font-medium text-gray-700 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition"
                        >
                            Logout
                        </button>
                    </div>
                </div>
            </header>

            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                    {/* Prediction Form */}
                    <div className="bg-white rounded-xl shadow-md p-6">
                        <h2 className="text-xl font-semibold text-gray-900 mb-6">Predict User Churn</h2>

                        {error && (
                            <div className="mb-4 p-4 bg-red-50 border border-red-200 text-red-700 rounded-lg">
                                {error}
                            </div>
                        )}

                        <form onSubmit={handleSubmit} className="space-y-4">
                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                    User ID
                                </label>
                                <input
                                    type="text"
                                    name="external_user_id"
                                    value={formData.external_user_id}
                                    onChange={handleChange}
                                    required
                                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    placeholder="usr_123"
                                />
                            </div>

                            <div className="grid grid-cols-2 gap-4">
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Login Frequency (per week)
                                    </label>
                                    <input
                                        type="number"
                                        name="login_frequency"
                                        value={formData.login_frequency}
                                        onChange={handleChange}
                                        required
                                        step="0.1"
                                        min="0"
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    />
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Features Used
                                    </label>
                                    <input
                                        type="number"
                                        name="feature_usage_count"
                                        value={formData.feature_usage_count}
                                        onChange={handleChange}
                                        required
                                        min="0"
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    />
                                </div>
                            </div>

                            <div className="grid grid-cols-2 gap-4">
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Support Tickets
                                    </label>
                                    <input
                                        type="number"
                                        name="support_tickets"
                                        value={formData.support_tickets}
                                        onChange={handleChange}
                                        required
                                        min="0"
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    />
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Days Since Last Login
                                    </label>
                                    <input
                                        type="number"
                                        name="last_login_days_ago"
                                        value={formData.last_login_days_ago}
                                        onChange={handleChange}
                                        required
                                        min="0"
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    />
                                </div>
                            </div>

                            <div className="grid grid-cols-2 gap-4">
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Account Age (days)
                                    </label>
                                    <input
                                        type="number"
                                        name="account_age_days"
                                        value={formData.account_age_days}
                                        onChange={handleChange}
                                        required
                                        min="0"
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    />
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-1">
                                        Subscription Tier
                                    </label>
                                    <select
                                        name="subscription_tier"
                                        value={formData.subscription_tier}
                                        onChange={handleChange}
                                        required
                                        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                    >
                                        <option value="free">Free</option>
                                        <option value="basic">Basic</option>
                                        <option value="pro">Pro</option>
                                        <option value="enterprise">Enterprise</option>
                                    </select>
                                </div>
                            </div>

                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                    Payment Failures
                                </label>
                                <input
                                    type="number"
                                    name="payment_failures"
                                    value={formData.payment_failures}
                                    onChange={handleChange}
                                    required
                                    min="0"
                                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                                />
                            </div>

                            <button
                                type="submit"
                                disabled={isLoading}
                                className="w-full bg-indigo-600 text-white py-3 px-4 rounded-lg font-medium hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 transition disabled:opacity-50 disabled:cursor-not-allowed"
                            >
                                {isLoading ? 'Predicting...' : 'Predict Churn'}
                            </button>
                        </form>
                    </div>

                    {/* Prediction Results */}
                    <div className="bg-white rounded-xl shadow-md p-6">
                        <h2 className="text-xl font-semibold text-gray-900 mb-6">Prediction Results</h2>

                        {prediction ? (
                            <div className="space-y-6">
                                <div>
                                    <h3 className="text-sm font-medium text-gray-500 mb-2">User ID</h3>
                                    <p className="text-lg font-semibold text-gray-900">
                                        {prediction.external_user_id}
                                    </p>
                                </div>

                                <div>
                                    <h3 className="text-sm font-medium text-gray-500 mb-2">Churn Probability</h3>
                                    <div className="flex items-center">
                                        <div className="flex-1 bg-gray-200 rounded-full h-4">
                                            <div
                                                className="bg-indigo-600 h-4 rounded-full transition-all duration-500"
                                                style={{ width: `${prediction.churn_probability * 100}%` }}
                                            ></div>
                                        </div>
                                        <span className="ml-4 text-2xl font-bold text-gray-900">
                                            {(prediction.churn_probability * 100).toFixed(1)}%
                                        </span>
                                    </div>
                                </div>

                                <div>
                                    <h3 className="text-sm font-medium text-gray-500 mb-2">Risk Level</h3>
                                    <div
                                        className={`inline-block px-4 py-2 rounded-lg border-2 font-semibold ${getRiskColor(
                                            prediction.risk_level
                                        )}`}
                                    >
                                        {prediction.risk_level.toUpperCase()}
                                    </div>
                                </div>

                                <div>
                                    <h3 className="text-sm font-medium text-gray-500 mb-2">Model Confidence</h3>
                                    <p className="text-lg font-semibold text-gray-900">
                                        {(prediction.confidence * 100).toFixed(1)}%
                                    </p>
                                </div>

                                <div className="pt-4 border-t border-gray-200">
                                    <h3 className="text-sm font-medium text-gray-700 mb-2">Recommendation</h3>
                                    <p className="text-gray-600">
                                        {prediction.risk_level === 'high' &&
                                            'Immediate action recommended. Consider reaching out to this user with retention offers.'}
                                        {prediction.risk_level === 'medium' &&
                                            'Monitor closely. Engage with personalized content or product updates.'}
                                        {prediction.risk_level === 'low' &&
                                            'User is engaged. Focus on maintaining current satisfaction levels.'}
                                    </p>
                                </div>
                            </div>
                        ) : (
                            <div className="flex items-center justify-center h-64 text-gray-400">
                                <div className="text-center">
                                    <svg
                                        className="mx-auto h-12 w-12 text-gray-300"
                                        fill="none"
                                        viewBox="0 0 24 24"
                                        stroke="currentColor"
                                        aria-hidden="true"
                                    >
                                        <path
                                            strokeLinecap="round"
                                            strokeLinejoin="round"
                                            strokeWidth={2}
                                            d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"
                                        />
                                    </svg>
                                    <p className="mt-2">No prediction yet</p>
                                    <p className="text-sm">Fill out the form and click Predict Churn</p>
                                </div>
                            </div>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};
