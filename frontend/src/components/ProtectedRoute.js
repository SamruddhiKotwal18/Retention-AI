"use strict";
/**
 * Protected Route Component
 *
 * Redirects to login if user is not authenticated
 */
Object.defineProperty(exports, "__esModule", { value: true });
exports.ProtectedRoute = void 0;
var react_router_dom_1 = require("react-router-dom");
var contexts_1 = require("../contexts");
var ProtectedRoute = function (_a) {
    var children = _a.children;
    var _b = (0, contexts_1.useAuth)(), isAuthenticated = _b.isAuthenticated, isLoading = _b.isLoading;
    if (isLoading) {
        return (<div className="flex items-center justify-center min-h-screen">
                <div className="text-xl">Loading...</div>
            </div>);
    }
    if (!isAuthenticated) {
        return <react_router_dom_1.Navigate to="/login" replace/>;
    }
    return <>{children}</>;
};
exports.ProtectedRoute = ProtectedRoute;
