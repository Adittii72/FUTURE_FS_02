import { useState, useEffect, useRef } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';
import { useWishlist } from '../context/WishlistContext';
import { useTheme } from '../context/ThemeContext';

function Header() {
  const { user, logout } = useAuth();
  const { cart } = useCart();
  const { wishlist } = useWishlist();
  const { theme, toggleTheme } = useTheme();
  const navigate = useNavigate();
  const [showProfileMenu, setShowProfileMenu] = useState(false);
  const profileMenuRef = useRef(null);

  const cartCount = cart.reduce((sum, item) => sum + item.quantity, 0);
  const wishlistCount = wishlist.length;

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (profileMenuRef.current && !profileMenuRef.current.contains(event.target)) {
        setShowProfileMenu(false);
      }
    };

    const handleEscape = (event) => {
      if (event.key === 'Escape') {
        setShowProfileMenu(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    document.addEventListener('keydown', handleEscape);

    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
      document.removeEventListener('keydown', handleEscape);
    };
  }, []);

  const handleLogout = () => {
    logout();
    setShowProfileMenu(false);
    navigate('/');
  };

  const getInitials = () => {
    if (!user) return '';
    return `${user.first_name?.[0] || ''}${user.last_name?.[0] || ''}`.toUpperCase();
  };

  return (
    <header className="header">
      <div className="header-top">
        <div className="container">
          ✨ Free Shipping on Orders Over ₹500 | 30-Day Returns
        </div>
      </div>
      
      <div className="header-main">
        <div className="container">
          <div className="header-content">
            <Link to="/" className="logo">
              ZeeFash
            </Link>
            
            <div className="search-bar">
              <input 
                type="text" 
                placeholder="Search for products..." 
              />
              <span className="search-icon">🔍</span>
            </div>
            
            <div className="header-actions">
              <button
                className="icon-btn theme-toggle"
                onClick={toggleTheme}
                aria-label="Toggle theme"
                title={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`}
              >
                {theme === 'light' ? '🌙' : '☀️'}
              </button>

              <Link to="/wishlist" className="icon-btn">
                ❤️
                {wishlistCount > 0 && <span className="badge">{wishlistCount}</span>}
              </Link>
              
              <Link to="/cart" className="icon-btn">
                🛒
                {cartCount > 0 && <span className="badge">{cartCount}</span>}
              </Link>
              
              {user ? (
                <div className="profile-dropdown" ref={profileMenuRef}>
                  <button 
                    className="profile-trigger"
                    onClick={() => setShowProfileMenu(!showProfileMenu)}
                    aria-expanded={showProfileMenu}
                    aria-haspopup="true"
                  >
                    <div className="profile-avatar">
                      {getInitials()}
                    </div>
                    <span className="profile-name">{user.first_name}</span>
                    <span className="dropdown-arrow">▼</span>
                  </button>
                  
                  {showProfileMenu && (
                    <div className="profile-menu">
                      <div className="profile-menu-header">
                        <div className="profile-avatar-large">
                          {getInitials()}
                        </div>
                        <div>
                          <p className="profile-menu-name">{user.first_name} {user.last_name}</p>
                          <p className="profile-menu-email">{user.email}</p>
                        </div>
                      </div>
                      <div className="profile-menu-divider"></div>
                      <Link to="/profile" className="profile-menu-item" onClick={() => setShowProfileMenu(false)}>
                        <span className="menu-icon">👤</span>
                        Profile
                      </Link>
                      <Link to="/profile?tab=orders" className="profile-menu-item" onClick={() => setShowProfileMenu(false)}>
                        <span className="menu-icon">📦</span>
                        Orders
                      </Link>
                      <Link to="/wishlist" className="profile-menu-item" onClick={() => setShowProfileMenu(false)}>
                        <span className="menu-icon">❤️</span>
                        Wishlist
                      </Link>
                      <Link to="/cart" className="profile-menu-item" onClick={() => setShowProfileMenu(false)}>
                        <span className="menu-icon">🛒</span>
                        Cart
                      </Link>
                      <div className="profile-menu-divider"></div>
                      <button className="profile-menu-item" onClick={handleLogout}>
                        <span className="menu-icon">🚪</span>
                        Logout
                      </button>
                    </div>
                  )}
                </div>
              ) : (
                <Link to="/login" className="btn btn-primary">
                  Login
                </Link>
              )}
            </div>
          </div>
        </div>
      </div>
      
      <nav className="nav">
        <div className="container">
          <ul className="nav-links">
            <li><Link to="/">Home</Link></li>
            <li><Link to="/shop/women">Women</Link></li>
            <li><Link to="/shop/accessories">Accessories</Link></li>
          </ul>
        </div>
      </nav>
    </header>
  );
}

export default Header;
