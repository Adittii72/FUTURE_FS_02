import { useState, useEffect } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useTheme } from '../context/ThemeContext';
import AccountDetails from '../components/profile/AccountDetails';
import ChangePassword from '../components/profile/ChangePassword';
import Addresses from '../components/profile/Addresses';
import ProfileWishlist from '../components/profile/ProfileWishlist';
import Orders from '../components/profile/Orders';
import Security from '../components/profile/Security';
import '../styles/Profile.css';

function Profile() {
  const { user, logout } = useAuth();
  const { theme, toggleTheme } = useTheme();
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const [activeTab, setActiveTab] = useState(searchParams.get('tab') || 'account');

  useEffect(() => {
    if (!user) {
      navigate('/login');
    }
  }, [user, navigate]);

  useEffect(() => {
    const tab = searchParams.get('tab');
    if (tab) {
      setActiveTab(tab);
    }
  }, [searchParams]);

  const handleTabChange = (tab) => {
    setActiveTab(tab);
    setSearchParams({ tab });
  };

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  if (!user) return null;

  const tabs = [
    { id: 'account', label: 'Account Details', icon: '👤' },
    { id: 'password', label: 'Change Password', icon: '🔒' },
    { id: 'addresses', label: 'Addresses', icon: '📍' },
    { id: 'wishlist', label: 'Wishlist', icon: '❤️' },
    { id: 'orders', label: 'Orders', icon: '📦' },
    { id: 'security', label: 'Security & Privacy', icon: '🛡️' }
  ];

  return (
    <div className="profile-page">
      <div className="container">
        {/* Profile Header */}
        <div className="profile-header">
          <div className="profile-avatar">
            <div className="avatar-circle">
              {user.first_name?.[0]}{user.last_name?.[0]}
            </div>
          </div>
          <div className="profile-info">
            <h1>{user.first_name} {user.last_name}</h1>
            <p className="profile-email">{user.email}</p>
          </div>
          <div className="profile-actions">
            <button
              className="theme-toggle-btn"
              onClick={toggleTheme}
              aria-label="Toggle theme"
            >
              {theme === 'light' ? '🌙' : '☀️'}
            </button>
            <button className="btn btn-outline" onClick={handleLogout}>
              Logout
            </button>
          </div>
        </div>

        {/* Profile Content */}
        <div className="profile-content">
          {/* Sidebar Navigation */}
          <aside className="profile-sidebar">
            <nav className="profile-nav">
              {tabs.map(tab => (
                <button
                  key={tab.id}
                  className={`profile-nav-item ${activeTab === tab.id ? 'active' : ''}`}
                  onClick={() => handleTabChange(tab.id)}
                >
                  <span className="nav-icon">{tab.icon}</span>
                  <span className="nav-label">{tab.label}</span>
                </button>
              ))}
            </nav>
          </aside>

          {/* Main Content Area */}
          <main className="profile-main">
            {activeTab === 'account' && <AccountDetails />}
            {activeTab === 'password' && <ChangePassword />}
            {activeTab === 'addresses' && <Addresses />}
            {activeTab === 'wishlist' && <ProfileWishlist />}
            {activeTab === 'orders' && <Orders />}
            {activeTab === 'security' && <Security />}
          </main>
        </div>
      </div>
    </div>
  );
}

export default Profile;
