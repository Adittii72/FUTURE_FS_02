import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { useWishlist } from '../context/WishlistContext';

function ProductCard({ product }) {
  const navigate = useNavigate();
  const { addToCart } = useCart();
  const { wishlist, addToWishlist, removeFromWishlist } = useWishlist();
  const [isAdding, setIsAdding] = useState(false);

  const isInWishlist = wishlist.some(item => item.id === product.id);

  const handleAddToCart = (e) => {
    e.stopPropagation();
    setIsAdding(true);
    addToCart(product);
    setTimeout(() => setIsAdding(false), 1000);
  };

  const handleWishlist = (e) => {
    e.stopPropagation();
    if (isInWishlist) {
      removeFromWishlist(product.id);
    } else {
      addToWishlist(product);
    }
  };

  const handleClick = () => {
    navigate(`/products/${product.id}`);
  };

  return (
    <div className="product-card fade-in" onClick={handleClick}>
      <div className="product-image">
        <img 
          src={product.primary_image || 'https://via.placeholder.com/300x400?text=Product'} 
          alt={product.title} 
        />
        {product.is_featured && <span className="product-badge">Featured</span>}
        <button 
          className={`wishlist-btn ${isInWishlist ? 'active' : ''}`}
          onClick={handleWishlist}
        >
          {isInWishlist ? '❤️' : '🤍'}
        </button>
      </div>
      
      <div className="product-info">
        <div className="product-category">{product.category}</div>
        <h3 className="product-name">{product.title}</h3>
        
        <div className="product-rating">
          <span className="stars">
            {[...Array(5)].map((_, i) => (
              <span key={i}>{i < Math.floor(product.rating) ? '⭐' : '☆'}</span>
            ))}
          </span>
          <span className="rating-count">({product.rating})</span>
        </div>
        
        <div className="product-footer">
          <div className="product-price">₹{product.price}</div>
          <button 
            className="add-to-cart-btn"
            onClick={handleAddToCart}
            disabled={isAdding}
          >
            {isAdding ? '✓' : '🛒'}
          </button>
        </div>
      </div>
    </div>
  );
}

export default ProductCard;
