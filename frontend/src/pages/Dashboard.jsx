import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';
import { useWishlist } from '../context/WishlistContext';
import '../styles/Dashboard.css';

function Dashboard() {
  const { user } = useAuth();
  const { cart } = useCart();
  const { wishlist } = useWishlist();
  const navigate = useNavigate();
  const [recentlyViewed, setRecentlyViewed] = useState([]);
  const [recommended, setRecommended] = useState([]);
  const [orderCount, setOrderCount] = useState(0);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!user) {
      navigate('/login');
      return;
    }

    loadDashboardData();
  }, [user]);

  const loadDashboardData = async () => {
    try {
      // Fetch orders from API
      const token = localStorage.getItem('token');
      if (token) {
        const response = await fetch('http://localhost:8000/api/orders/', {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        if (response.ok) {
          const orders = await response.json();
          setOrderCount(orders.length || 0);
        }
      }

      // Fetch recommended products from API
      const userCategory = user?.preferred_category || 'women';
      const productsResponse = await fetch(
        `http://localhost:8000/api/products/?category=${userCategory}&per_page=8`
      );
      if (productsResponse.ok) {
        const productsData = await productsResponse.json();
        setRecommended(productsData.results || productsData);
      }

      // Get recently viewed from localStorage and fetch their details
      const viewed = JSON.parse(localStorage.getItem('recentlyViewed') || '[]');
      if (viewed.length > 0) {
        // Fetch all products and filter by viewed IDs
        const allProductsResponse = await fetch('http://localhost:8000/api/products/?per_page=100');
        if (allProductsResponse.ok) {
          const allProductsData = await allProductsResponse.json();
          const allProducts = allProductsData.results || allProductsData;
          const viewedProducts = allProducts.filter(p => viewed.includes(p.id)).slice(0, 4);
          setRecentlyViewed(viewedProducts);
        }
      }
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price);
  };

  const handleProductClick = (productId) => {
    // Add to recently viewed
    const viewed = JSON.parse(localStorage.getItem('recentlyViewed') || '[]');
    const updated = [productId, ...viewed.filter(id => id !== productId)].slice(0, 10);
    localStorage.setItem('recentlyViewed', JSON.stringify(updated));
    
    navigate(`/product/${productId}`);
  };

  return (
    <div className="dashboard">
      <div className="container">
        {/* Welcome Hero */}
        <section className="welcome-hero">
          <div className="welcome-content">
            <h1>Welcome back, {user?.first_name || 'Fashionista'}! 👋</h1>
            <p>Ready to discover your next favorite piece?</p>
            <div className="quick-actions">
              <Link to="/shop/women" className="btn btn-primary">
                Shop Women
              </Link>
              <Link to="/shop/accessories" className="btn btn-secondary">
                Shop Accessories
              </Link>
              <Link to="/wishlist" className="btn btn-outline">
                My Wishlist
              </Link>
              <Link to="/profile?tab=orders" className="btn btn-outline">
                My Orders
              </Link>
            </div>
          </div>
        </section>

        {/* Quick Stats */}
        <section className="quick-stats">
          <div className="stat-card">
            <div className="stat-icon">❤️</div>
            <div className="stat-info">
              <h3>{wishlist.length}</h3>
              <p>Saved Items</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">🛒</div>
            <div className="stat-info">
              <h3>{cart.reduce((sum, item) => sum + item.quantity, 0)}</h3>
              <p>Items in Cart</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">📦</div>
            <div className="stat-info">
              <h3>{loading ? '...' : orderCount}</h3>
              <p>Total Orders</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">⭐</div>
            <div className="stat-info">
              <h3>{recentlyViewed.length}</h3>
              <p>Recently Viewed</p>
            </div>
          </div>
        </section>

        {/* Recommended Products */}
        <section className="dashboard-section">
          <div className="section-header">
            <h2>Recommended for You</h2>
            <Link to="/shop/women" className="view-all-link">View All →</Link>
          </div>
          {loading ? (
            <div className="loading-container">
              <div className="spinner"></div>
            </div>
          ) : (
            <div className="products-grid">
              {recommended.map(product => (
                <div
                  key={product.id}
                  className="product-card"
                  onClick={() => handleProductClick(product.id)}
                >
                  <div className="product-image">
                    <img src={product.primary_image || product.images?.[0]} alt={product.title} />
                    <span className={`stock-badge ${product.stock_status === 'low_stock' ? 'low' : ''}`}>
                      {product.stock_status === 'out_of_stock' ? 'Out of Stock' : product.stock_status === 'low_stock' ? 'Low Stock' : 'In Stock'}
                    </span>
                  </div>
                  <div className="product-info">
                    <h3 className="product-title">{product.title}</h3>
                    <div className="product-rating">
                      {'⭐'.repeat(Math.floor(product.rating))}
                      <span className="rating-value">({product.rating})</span>
                    </div>
                    <p className="product-price">{formatPrice(product.price)}</p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* Recently Viewed */}
        {recentlyViewed.length > 0 && (
          <section className="dashboard-section">
            <div className="section-header">
              <h2>Recently Viewed</h2>
            </div>
            <div className="products-ribbon">
              {recentlyViewed.map(product => (
                <div
                  key={product.id}
                  className="product-card-small"
                  onClick={() => handleProductClick(product.id)}
                >
                  <img src={product.primary_image || product.images?.[0]} alt={product.title} />
                  <h4>{product.title}</h4>
                  <p>{formatPrice(product.price)}</p>
                </div>
              ))}
            </div>
          </section>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
