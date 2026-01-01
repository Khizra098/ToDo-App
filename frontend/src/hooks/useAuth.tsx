import React, { useState, useEffect, createContext, useContext, ReactNode } from 'react';
import api from '../services/api';

interface User {
  id: string;
  email: string;
}

interface AuthContextType {
  user: User | null;
  token: string | null;
  loading: boolean;
  signup: (email: string, password: string) => Promise<void>;
  signin: (email: string, password: string) => Promise<void>;
  signout: () => Promise<void>;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check for existing token in localStorage on initial load
    const storedToken = localStorage.getItem('auth_token');
    if (storedToken) {
      api.setToken(storedToken);
      setToken(storedToken);
      // In a real app, you might want to fetch user details here
      // For now, we'll just set a placeholder user
      setUser({ id: 'demo_user', email: 'demo@example.com' });
    }
    setLoading(false);
  }, []);

  const signup = async (email: string, password: string) => {
    try {
      const data = await api.signup(email, password);
      const { user: userData, token: newToken } = data;

      api.setToken(newToken);
      localStorage.setItem('auth_token', newToken);
      setToken(newToken);
      setUser(userData);
    } catch (error) {
      throw error;
    }
  };

  const signin = async (email: string, password: string) => {
    try {
      const data = await api.signin(email, password);
      const { user: userData, token: newToken } = data;

      api.setToken(newToken);
      localStorage.setItem('auth_token', newToken);
      setToken(newToken);
      setUser(userData);
    } catch (error) {
      throw error;
    }
  };

  const signout = async () => {
    try {
      await api.signout();
      localStorage.removeItem('auth_token');
      api.clearToken();
      setToken(null);
      setUser(null);
    } catch (error) {
      // Even if the signout request fails, clear local state
      localStorage.removeItem('auth_token');
      api.clearToken();
      setToken(null);
      setUser(null);
    }
  };

  const value: AuthContextType = {
    user,
    token,
    loading,
    signup,
    signin,
    signout,
    isAuthenticated: !!token,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};