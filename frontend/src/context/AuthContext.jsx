import React, { createContext, useState, useEffect, useCallback } from 'react';
import api, { setCsrfToken } from '../services/api.js';

export const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [csrf, setCsrf] = useState(null);

  const refreshCsrf = useCallback(async () => {
    try {
      const res = await api.get('/auth/csrf');
      const token = res.data.csrfToken;
      setCsrfToken(token);
      setCsrf(token);
      return token;
    } catch (e) {
      return null;
    }
  }, []);

  const fetchProfile = useCallback(async () => {
    try {
      const res = await api.get('/auth/profile');
      setUser(res.data.user);
      return res.data.user;
    } catch (e) {
      setUser(null);
      return null;
    }
  }, []);

  useEffect(() => {
    (async () => {
      await refreshCsrf();
      await fetchProfile();
      setLoading(false);
    })();
  }, [refreshCsrf, fetchProfile]);

  const register = async (payload) => {
    const res = await api.post('/auth/register', payload);
    if (res.data.csrfToken) {
      setCsrfToken(res.data.csrfToken);
      setCsrf(res.data.csrfToken);
    }
    setUser(res.data.user);
    return res.data;
  };

  const login = async (payload) => {
    const res = await api.post('/auth/login', payload);
    if (res.data.csrfToken) {
      setCsrfToken(res.data.csrfToken);
      setCsrf(res.data.csrfToken);
    }
    setUser(res.data.user);
    return res.data;
  };

  const logout = async () => {
    try {
      await api.post('/auth/logout');
    } catch (e) {}
    setUser(null);
    await refreshCsrf();
  };

  const updateProfile = async (payload) => {
    const res = await api.put('/auth/profile', payload);
    setUser(res.data.user);
    return res.data;
  };

  const changePassword = async (payload) => {
    const res = await api.put('/auth/change-password', payload);
    return res.data;
  };

  return (
    <AuthContext.Provider
      value={{ user, loading, csrf, register, login, logout, fetchProfile, updateProfile, changePassword, refreshCsrf }}
    >
      {children}
    </AuthContext.Provider>
  );
};