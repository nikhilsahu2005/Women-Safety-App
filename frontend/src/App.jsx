import React, { useContext } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { AuthContext } from './context/AuthContext.jsx';
import { ToastProvider } from './components/Toast.jsx';
import Navbar from './components/Navbar.jsx';
import ProtectedRoute from './components/ProtectedRoute.jsx';
import LandingPage from './pages/LandingPage.jsx';
import Register from './pages/Register.jsx';
import Login from './pages/Login.jsx';
import Dashboard from './pages/Dashboard.jsx';
import EmergencyContacts from './pages/EmergencyContacts.jsx';
import SOSHistory from './pages/SOSHistory.jsx';
import Profile from './pages/Profile.jsx';
import Track from './pages/Track.jsx';
import NotFound from './pages/NotFound.jsx';

const App = () => {
  const { user, loading } = useContext(AuthContext);
  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <div className="h-10 w-10 animate-spin rounded-full border-4 border-navy-900 border-t-transparent" />
      </div>
    );
  }
  return (
    <ToastProvider>
      <Navbar />
      <Routes>
        <Route path="/" element={user ? <Navigate to="/dashboard" replace /> : <LandingPage />} />
        <Route path="/register" element={user ? <Navigate to="/dashboard" replace /> : <Register />} />
        <Route path="/login" element={user ? <Navigate to="/dashboard" replace /> : <Login />} />
        <Route path="/dashboard" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
        <Route path="/contacts" element={<ProtectedRoute><EmergencyContacts /></ProtectedRoute>} />
        <Route path="/history" element={<ProtectedRoute><SOSHistory /></ProtectedRoute>} />
        <Route path="/profile" element={<ProtectedRoute><Profile /></ProtectedRoute>} />
        <Route path="/track/:token" element={<Track />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </ToastProvider>
  );
};

export default App;