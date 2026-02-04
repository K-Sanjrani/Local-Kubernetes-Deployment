import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import HomePage from './pages/HomePage';
import TodoPage from './pages/TodoPage';
import LoginPage from './pages/LoginPage';
import SignupPage from './pages/SignupPage';
import ChatPage from './pages/ChatPage';
import DemoPage from './pages/DemoPage';
import AboutPage from './pages/AboutPage';
import FeaturesPage from './pages/FeaturesPage';
import TechnicalOverviewPage from './pages/TechnicalOverviewPage';
import ImplementationPage from './pages/ImplementationPage';
import AcceptanceCriteriaPage from './pages/AcceptanceCriteriaPage';
import './App.css';

// Simple authentication context simulation
const App = () => {
  const [isAuthenticated, setIsAuthenticated] = useState<boolean | null>(null); // null = loading

  // Check if user is logged in when app loads
  useEffect(() => {
    const token = localStorage.getItem('token');
    const user = localStorage.getItem('user');

    if (token && user) {
      setIsAuthenticated(true);
    } else {
      setIsAuthenticated(false);
    }
  }, []);

  // Protected route component
  const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
    if (isAuthenticated === null) {
      // Loading state - could render a spinner here
      return <div>Loading...</div>;
    }

    return isAuthenticated ? children : <Navigate to="/login" />;
  };

  // Public route that redirects if user is already logged in
  const PublicRoute = ({ children }: { children: React.ReactNode }) => {
    if (isAuthenticated === null) {
      // Loading state
      return <div>Loading...</div>;
    }

    return !isAuthenticated ? children : <Navigate to="/todos" />;
  };

  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<HomePage />} />

          {/* Public routes - only accessible when not logged in */}
          <Route
            path="/login"
            element={
              <PublicRoute>
                <LoginPage />
              </PublicRoute>
            }
          />
          <Route
            path="/signup"
            element={
              <PublicRoute>
                <SignupPage />
              </PublicRoute>
            }
          />

          {/* Protected routes - only accessible when logged in */}
          <Route
            path="/todos"
            element={
              <ProtectedRoute>
                <TodoPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/chat"
            element={
              <ProtectedRoute>
                <ChatPage />
              </ProtectedRoute>
            }
          />

          {/* Demo route - accessible to all users */}
          <Route
            path="/demo"
            element={<DemoPage />}
          />

          {/* About route - accessible to all users */}
          <Route
            path="/about"
            element={<AboutPage />}
          />

          {/* Features route - accessible to all users */}
          <Route
            path="/features"
            element={<FeaturesPage />}
          />

          {/* Technical Overview route - accessible to all users */}
          <Route
            path="/technical-overview"
            element={<TechnicalOverviewPage />}
          />

          {/* Implementation Details route - accessible to all users */}
          <Route
            path="/implementation"
            element={<ImplementationPage />}
          />

          {/* Acceptance Criteria route - accessible to all users */}
          <Route
            path="/acceptance"
            element={<AcceptanceCriteriaPage />}
          />
        </Routes>
      </div>
    </Router>
  );
};

export default App;