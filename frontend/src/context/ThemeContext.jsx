import { createContext, useContext, useState, useEffect } from 'react';
import { useAuth } from './AuthContext';
import api from '../services/api';

const ThemeContext = createContext();

export function ThemeProvider({ children }) {
  const { user } = useAuth();
  const [theme, setTheme] = useState('light');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadTheme();
  }, [user]);

  const loadTheme = async () => {
    try {
      if (user) {
        // Try to get theme from user profile
        try {
          const response = await api.get('/accounts/profile/');
          const userTheme = response.data.theme_preference || 'light';
          applyTheme(userTheme);
        } catch (error) {
          console.error('Failed to load theme preference:', error);
          // Use default theme
          applyTheme('light');
        }
      } else {
        // Get from localStorage or system preference
        const savedTheme = localStorage.getItem('zeefash_theme');
        if (savedTheme) {
          applyTheme(savedTheme);
        } else {
          const systemTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
          applyTheme(systemTheme);
        }
      }
    } catch (error) {
      // Fallback to localStorage or system
      const savedTheme = localStorage.getItem('zeefash_theme') || 'light';
      applyTheme(savedTheme);
    } finally {
      setLoading(false);
    }
  };

  const applyTheme = (newTheme) => {
    setTheme(newTheme);
    document.documentElement.classList.remove('theme-light', 'theme-dark');
    document.documentElement.classList.add(`theme-${newTheme}`);
    localStorage.setItem('zeefash_theme', newTheme);
  };

  const toggleTheme = async () => {
    const newTheme = theme === 'light' ? 'dark' : 'light';
    applyTheme(newTheme);

    // Save to backend if user is logged in
    if (user) {
      try {
        await api.put('/accounts/profile/', { theme_preference: newTheme });
      } catch (error) {
        console.error('Failed to save theme preference:', error);
      }
    }
  };

  return (
    <ThemeContext.Provider value={{ theme, toggleTheme, loading }}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme() {
  return useContext(ThemeContext);
}
