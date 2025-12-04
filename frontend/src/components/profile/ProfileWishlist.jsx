import { useNavigate } from 'react-router-dom';
import { useWishlist } from '../../context/WishlistContext';
import { useCart } from '../../context/CartContext';

function ProfileWishlist() {
  const { wishlist, removeFromWishlist } = useWishlist();
  const { addToCart } = useCart();
  const navigate = useNavigate();

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price);
  };

  const handleMoveToCart = (product) => {
    addToCart(product);
    removeFromWishlist(product.id);
  };

  return (
    <div className="profile-section">
      <h2>My Wishlist</h2>
      <p className="section-description">Items you've saved for later</p>

      {wishlist.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">❤️</div>
          <h3>Your wishlist is empty</h3>
          <p>Save items you love to buy them later</p>
          <button className="btn btn-primary" onClick={() => navigate('/shop/women')}>
            Start Shopping
          </button>
        </div>
      ) : (
        <div className="wishlist-grid">
          {wishlist.map(product => (
            <div key={product.id} className="wishlist-item card">
              <img 
                src={product.primary_image || product.images?.[0]} 
                alt={product.title}
                onClick={() => navigate(`/product/${product.id}`)}
              />
              <div className="wishlist-info">
                <h4>{product.title}</h4>
                <p className="price">{formatPrice(product.price)}</p>
                <div className="wishlist-actions">
                  <button 
                    className="btn btn-primary btn-sm"
                    onClick={() => handleMoveToCart(product)}
                  >
                    Add to Cart
                  </button>
                  <button 
                    className="btn btn-outline btn-sm"
                    onClick={() => removeFromWishlist(product.id)}
                  >
                    Remove
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default ProfileWishlist;
