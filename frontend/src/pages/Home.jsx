import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import LandingPage from './LandingPage';
import Dashboard from './Dashboard';

function Home() {
  const { user, loading } = useAuth();

  // Show loading state while checking auth
  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
      </div>
    );
  }

  // If user is logged in, show Dashboard
  // If user is not logged in, show LandingPage
  return user ? <Dashboard /> : <LandingPage />;
}

export default Home;
