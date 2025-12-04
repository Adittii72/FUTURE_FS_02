import { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import '../styles/LandingPage.css';

function LandingPage() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [currentSlide, setCurrentSlide] = useState(0);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchSuggestions, setSearchSuggestions] = useState([]);
  const [email, setEmail] = useState('');
  const [trendingProducts, setTrendingProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTrendingProducts();
  }, []);

  const fetchTrendingProducts = async () => {
    try {
      const response = await fetch(`http://localhost:8000/api/products/featured/?_t=${Date.now()}`, {
        cache: 'no-store'
      });
      const data = await response.json();
      setTrendingProducts((data.results || data).slice(0, 8));
    } catch (error) {
      console.error('Error fetching products:', error);
      setTrendingProducts([]);
    } finally {
      setLoading(false);
    }
  };

  const heroSlides = [
    {
      title: 'New Season Collection',
      subtitle: 'Discover the latest trends in women\'s fashion',
      image: 'https://images.unsplash.com/photo-1483985988355-763728e1935b?w=1200&h=600&fit=crop',
      cta: 'Shop Women',
      link: '/shop/women'
    },
    {
      title: 'Accessorize Your Style',
      subtitle: 'Complete your look with our exclusive accessories',
      image: 'https://images.unsplash.com/photo-1492707892479-7bc8d5a4ee93?w=1200&h=600&fit=crop',
      cta: 'Shop Accessories',
      link: '/shop/accessories'
    },
    {
      title: 'Exclusive Deals',
      subtitle: 'Up to 50% off on selected items',
      image: 'https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=1200&h=600&fit=crop',
      cta: 'Shop Now',
      link: '/shop/women'
    }
  ];

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % heroSlides.length);
    }, 5000);
    return () => clearInterval(timer);
  }, []);

  const handleSearch = (query) => {
    setSearchQuery(query);
    if (query.length > 1) {
      const suggestions = filteredProducts
        .filter(p => p.title.toLowerCase().includes(query.toLowerCase()))
        .slice(0, 5);
      setSearchSuggestions(suggestions);
    } else {
      setSearchSuggestions([]);
    }
  };

  const handleCTAClick = (link) => {
    if (!user) {
      navigate('/login', { state: { from: link } });
    } else {
      navigate(link);
    }
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price);
  };

  const handleNewsletterSubmit = (e) => {
    e.preventDefault();
    alert(`Thank you for subscribing! Check ${email} for your 10% off code.`);
    setEmail('');
  };

  return (
    <div className="landing-page">
      {/* Promo Bar */}
      <div className="promo-bar">
        <p>✨ Free shipping on orders over ₹2,500 | Easy 30-day returns</p>
      </div>

      {/* Hero Carousel */}
      <section className="hero-section">
        <div className="hero-carousel">
          {heroSlides.map((slide, index) => (
            <div
              key={index}
              className={`hero-slide ${index === currentSlide ? 'active' : ''}`}
              style={{ backgroundImage: `url(${slide.image})` }}
            >
              <div className="hero-content">
                <h1 className="hero-title">{slide.title}</h1>
                <p className="hero-subtitle">{slide.subtitle}</p>
                <div className="hero-ctas">
                  <button
                    className="btn btn-primary btn-large"
                    onClick={() => handleCTAClick(slide.link)}
                  >
                    {slide.cta}
                  </button>
                </div>
              </div>
            </div>
          ))}
          <div className="carousel-indicators">
            {heroSlides.map((_, index) => (
              <button
                key={index}
                className={`indicator ${index === currentSlide ? 'active' : ''}`}
                onClick={() => setCurrentSlide(index)}
                aria-label={`Go to slide ${index + 1}`}
              />
            ))}
          </div>
        </div>
      </section>

      {/* Category Tiles */}
      <section className="category-section container">
        <h2 className="section-title">Shop by Category</h2>
        <div className="category-grid">
          <div className="category-card">
            <img
              src="https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=600&h=400&fit=crop"
              alt="Women's Fashion"
            />
            <div className="category-overlay">
              <h3>Women</h3>
              <p>Explore the latest trends</p>
              <button
                className="btn btn-outline"
                onClick={() => handleCTAClick('/shop/women')}
              >
                Shop Women
              </button>
            </div>
          </div>
          <div className="category-card">
            <img
              src="https://images.unsplash.com/photo-1492707892479-7bc8d5a4ee93?w=600&h=400&fit=crop"
              alt="Accessories"
            />
            <div className="category-overlay">
              <h3>Accessories</h3>
              <p>Complete your look</p>
              <button
                className="btn btn-outline"
                onClick={() => handleCTAClick('/shop/accessories')}
              >
                Shop Accessories
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Trending Products */}
      <section className="trending-section container">
        <div className="section-header">
          <h2 className="section-title">Trending Now</h2>
          <Link to="/shop/women" className="view-all-link">View All →</Link>
        </div>
        {loading ? (
          <div className="loading-container">
            <div className="spinner"></div>
            <p>Loading products...</p>
          </div>
        ) : (
          <div className="products-grid">
            {trendingProducts.map((product) => (
              <div
                key={product.id}
                className="product-card"
                onClick={() => handleCTAClick(`/product/${product.id}`)}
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

      {/* Benefits Section */}
      <section className="benefits-section">
        <div className="container">
          <h2 className="section-title">Why Shop at ZeeFash?</h2>
          <div className="benefits-grid">
            <div className="benefit-card">
              <div className="benefit-icon">🚚</div>
              <h3>Free & Fast Delivery</h3>
              <p>Free shipping on orders over ₹2,500. Get your items delivered within 3-5 days.</p>
            </div>
            <div className="benefit-card">
              <div className="benefit-icon">↩️</div>
              <h3>Easy Returns</h3>
              <p>30-day hassle-free returns. Not satisfied? Send it back for free.</p>
            </div>
            <div className="benefit-card">
              <div className="benefit-icon">✨</div>
              <h3>Exclusive Collections</h3>
              <p>Curated fashion pieces you won't find anywhere else.</p>
            </div>
            <div className="benefit-card">
              <div className="benefit-icon">🔒</div>
              <h3>Secure Payments</h3>
              <p>100% secure transactions with multiple payment options.</p>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="how-it-works container">
        <h2 className="section-title">How It Works</h2>
        <div className="steps-grid">
          <div className="step-card">
            <div className="step-number">1</div>
            <h3>Browse</h3>
            <p>Explore our curated collections of women's fashion and accessories</p>
          </div>
          <div className="step-card">
            <div className="step-number">2</div>
            <h3>Add to Cart</h3>
            <p>Select your favorites and add them to your wishlist or cart</p>
          </div>
          <div className="step-card">
            <div className="step-number">3</div>
            <h3>Checkout</h3>
            <p>Secure checkout with multiple payment options and fast delivery</p>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="testimonials-section">
        <div className="container">
          <h2 className="section-title">What Our Customers Say</h2>
          <div className="testimonials-grid">
            <div className="testimonial-card">
              <div className="stars">⭐⭐⭐⭐⭐</div>
              <p className="testimonial-text">
                "Amazing quality and fast delivery! The dress I ordered fits perfectly and looks exactly like the pictures."
              </p>
              <p className="testimonial-author">— Priya S.</p>
            </div>
            <div className="testimonial-card">
              <div className="stars">⭐⭐⭐⭐⭐</div>
              <p className="testimonial-text">
                "Love the accessories collection! The leather bag is stunning and the quality is top-notch."
              </p>
              <p className="testimonial-author">— Ananya M.</p>
            </div>
            <div className="testimonial-card">
              <div className="stars">⭐⭐⭐⭐⭐</div>
              <p className="testimonial-text">
                "Best online shopping experience! Easy returns and excellent customer service."
              </p>
              <p className="testimonial-author">— Sneha K.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Newsletter */}
      <section className="newsletter-section">
        <div className="container">
          <div className="newsletter-content">
            <h2>Join Our Fashion Community</h2>
            <p>Subscribe to get exclusive deals and be the first to know about new arrivals</p>
            <form className="newsletter-form" onSubmit={handleNewsletterSubmit}>
              <input
                type="email"
                placeholder="Enter your email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
              <button type="submit" className="btn btn-primary">
                Get 10% Off
              </button>
            </form>
          </div>
        </div>
      </section>
    </div>
  );
}

export default LandingPage;
