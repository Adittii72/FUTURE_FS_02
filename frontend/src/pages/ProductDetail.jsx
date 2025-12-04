import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { useWishlist } from '../context/WishlistContext';
import { useAuth } from '../context/AuthContext';

function ProductDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { user } = useAuth();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);
  const [selectedSize, setSelectedSize] = useState('');
  const [selectedColor, setSelectedColor] = useState('');
  const [currentImageIndex, setCurrentImageIndex] = useState(0);
  const { addToCart } = useCart();
  const { wishlist, addToWishlist, removeFromWishlist } = useWishlist();

  const isInWishlist = product && wishlist.some(item => item.id === parseInt(id));

  useEffect(() => {
    loadProduct();
  }, [id]);

  const loadProduct = async () => {
    setLoading(true);
    try {
      const response = await fetch(`http://localhost:8000/api/products/${id}/`);
      if (response.ok) {
        const data = await response.json();
        setProduct(data);
        // Set default selections
        if (data.sizes && data.sizes.length > 0) {
          setSelectedSize(data.sizes[0]);
        }
        if (data.colors && data.colors.length > 0) {
          setSelectedColor(data.colors[0]);
        }
      } else {
        setProduct(null);
      }
    } catch (error) {
      console.error('Error fetching product:', error);
      setProduct(null);
    } finally {
      setLoading(false);
    }
  };

  const handleColorChange = (color) => {
    setSelectedColor(color);
    // Cycle to next image when color changes to simulate different color variant
    if (product.images && product.images.length > 1) {
      setCurrentImageIndex((prev) => (prev + 1) % product.images.length);
    }
  };

  const handleImageClick = (index) => {
    setCurrentImageIndex(index);
  };

  const handleAddToCart = () => {
    if (!user) {
      navigate('/login', { state: { from: `/product/${id}` } });
      return;
    }
    addToCart(product, quantity);
    navigate('/cart');
  };

  const handleWishlist = () => {
    if (!user) {
      navigate('/login', { state: { from: `/product/${id}` } });
      return;
    }
    if (isInWishlist) {
      removeFromWishlist(product.id);
    } else {
      addToWishlist(product);
    }
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price);
  };

  if (loading) {
    return (
      <div className="main">
        <div className="loading-container">
          <div className="spinner"></div>
        </div>
      </div>
    );
  }

  if (!product) {
    return (
      <div className="main">
        <div className="container">
          <div style={{ textAlign: 'center', padding: '4rem 0' }}>
            <h2>Product not found</h2>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="main">
      <div className="container">
        <div style={{ 
          display: 'grid', 
          gridTemplateColumns: '1fr 1fr', 
          gap: '3rem',
          alignItems: 'start'
        }}>
          <div>
            <img 
              src={product.images?.[currentImageIndex] || product.images?.[0] || 'https://via.placeholder.com/600x800'} 
              alt={product.title}
              style={{ 
                width: '100%', 
                borderRadius: '1rem',
                boxShadow: 'var(--shadow-xl)',
                transition: 'var(--transition)'
              }}
            />
            {product.images && product.images.length > 1 && (
              <div style={{ 
                display: 'grid', 
                gridTemplateColumns: 'repeat(4, 1fr)', 
                gap: '1rem',
                marginTop: '1rem'
              }}>
                {product.images.map((img, idx) => (
                  <img 
                    key={idx}
                    src={img} 
                    alt={`${product.title} ${idx + 1}`}
                    onClick={() => handleImageClick(idx)}
                    style={{ 
                      width: '100%', 
                      borderRadius: '0.5rem',
                      cursor: 'pointer',
                      border: currentImageIndex === idx ? '2px solid var(--primary)' : '2px solid transparent',
                      transition: 'var(--transition)',
                      opacity: currentImageIndex === idx ? 1 : 0.7
                    }}
                    onMouseEnter={(e) => e.target.style.opacity = 1}
                    onMouseLeave={(e) => e.target.style.opacity = currentImageIndex === idx ? 1 : 0.7}
                  />
                ))}
              </div>
            )}
          </div>

          <div>
            <div style={{ marginBottom: '1rem' }}>
              <span style={{ 
                color: 'var(--gray)', 
                textTransform: 'uppercase',
                fontSize: '0.875rem',
                letterSpacing: '0.05em'
              }}>
                {product.category}
              </span>
            </div>

            <h1 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>
              {product.title}
            </h1>

            <div style={{ 
              display: 'flex', 
              alignItems: 'center', 
              gap: '1rem',
              marginBottom: '1.5rem'
            }}>
              <div style={{ display: 'flex', gap: '0.25rem' }}>
                {[...Array(5)].map((_, i) => (
                  <span key={i} style={{ color: 'var(--accent)' }}>
                    {i < Math.floor(product.rating) ? '⭐' : '☆'}
                  </span>
                ))}
              </div>
              <span style={{ color: 'var(--gray)' }}>({product.rating}) {product.rating_count} reviews</span>
            </div>

            <div style={{ 
              fontSize: '2.5rem', 
              fontWeight: '700',
              color: 'var(--primary)',
              marginBottom: '2rem'
            }}>
              {formatPrice(product.price)}
            </div>

            <p style={{ 
              color: 'var(--gray)', 
              lineHeight: '1.8',
              marginBottom: '2rem'
            }}>
              {product.description || 'High-quality product crafted with attention to detail. Perfect for any occasion.'}
            </p>

            {/* Size Selector */}
            {product.sizes && product.sizes.length > 0 && (
              <div style={{ marginBottom: '1.5rem' }}>
                <label style={{ 
                  display: 'block', 
                  marginBottom: '0.5rem',
                  fontWeight: '600'
                }}>
                  Size
                </label>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  {product.sizes.map(size => (
                    <button
                      key={size}
                      onClick={() => setSelectedSize(size)}
                      className={`btn ${selectedSize === size ? 'btn-primary' : 'btn-outline'}`}
                      style={{ padding: '0.5rem 1rem' }}
                    >
                      {size}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Color Selector */}
            {product.colors && product.colors.length > 0 && (
              <div style={{ marginBottom: '1.5rem' }}>
                <label style={{ 
                  display: 'block', 
                  marginBottom: '0.5rem',
                  fontWeight: '600'
                }}>
                  Color
                </label>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  {product.colors.map(color => (
                    <button
                      key={color}
                      onClick={() => handleColorChange(color)}
                      className={`btn ${selectedColor === color ? 'btn-primary' : 'btn-outline'}`}
                      style={{ padding: '0.5rem 1rem' }}
                    >
                      {color}
                    </button>
                  ))}
                </div>
              </div>
            )}

            <div style={{ marginBottom: '2rem' }}>
              <label style={{ 
                display: 'block', 
                marginBottom: '0.5rem',
                fontWeight: '600'
              }}>
                Quantity
              </label>
              <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <button 
                  className="btn btn-outline"
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  style={{ padding: '0.75rem 1.25rem' }}
                >
                  -
                </button>
                <span style={{ 
                  minWidth: '60px', 
                  textAlign: 'center',
                  fontSize: '1.25rem',
                  fontWeight: '600'
                }}>
                  {quantity}
                </span>
                <button 
                  className="btn btn-outline"
                  onClick={() => setQuantity(quantity + 1)}
                  style={{ padding: '0.75rem 1.25rem' }}
                >
                  +
                </button>
              </div>
            </div>

            <div style={{ display: 'flex', gap: '1rem', marginBottom: '2rem' }}>
              <button 
                className="btn btn-primary"
                onClick={handleAddToCart}
                style={{ flex: 1 }}
              >
                Add to Cart
              </button>
              <button 
                className={`btn ${isInWishlist ? 'btn-secondary' : 'btn-outline'}`}
                onClick={handleWishlist}
                style={{ padding: '0.75rem 1.5rem' }}
              >
                {isInWishlist ? '❤️' : '🤍'}
              </button>
            </div>

            <div className="card" style={{ background: 'var(--gray-light)' }}>
              <h3 style={{ marginBottom: '1rem' }}>Product Details</h3>
              <ul style={{ listStyle: 'none', lineHeight: '2' }}>
                <li>✓ Free shipping on orders over ₹500</li>
                <li>✓ 30-day return policy</li>
                <li>✓ Secure payment</li>
                <li>✓ 24/7 customer support</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProductDetail;
