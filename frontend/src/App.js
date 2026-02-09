"use strict";
/**
 * Main Application Component
 *
 * Sets up routing and authentication context
 */
Object.defineProperty(exports, "__esModule", { value: true });
var react_router_dom_1 = require("react-router-dom");
var contexts_1 = require("./contexts");
var components_1 = require("./components");
var pages_1 = require("./pages");
require("./index.css");
function App() {
    return (<contexts_1.AuthProvider>
      <react_router_dom_1.BrowserRouter>
        <react_router_dom_1.Routes>
          {/* Public routes */}
          <react_router_dom_1.Route path="/login" element={<pages_1.LoginPage />}/>
          <react_router_dom_1.Route path="/register" element={<pages_1.RegisterPage />}/>

          {/* Protected routes */}
          <react_router_dom_1.Route path="/dashboard" element={<components_1.ProtectedRoute>
                <pages_1.DashboardPage />
              </components_1.ProtectedRoute>}/>

          {/* Default redirect */}
          <react_router_dom_1.Route path="/" element={<react_router_dom_1.Navigate to="/dashboard" replace/>}/>
          <react_router_dom_1.Route path="*" element={<react_router_dom_1.Navigate to="/dashboard" replace/>}/>
        </react_router_dom_1.Routes>
      </react_router_dom_1.BrowserRouter>
    </contexts_1.AuthProvider>);
}
exports.default = App;
