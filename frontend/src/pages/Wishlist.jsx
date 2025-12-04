import { Link } from 'react-router-dom';
import { useWishlist } from '../context/WishlistContext';
import { useCart } from '../context/CartContext';

function Wishlist() {
  const { wishlist, removeFromWishlist } = useWishlist();
  const { addToCart } = useCart();

  const handleMoveToCart = (product) => {
    addToCart(product);
    removeFromWishlist(product.id);
  };

  if (wishlist.length === 0) {
    return (
      <div className="main">
        <div className="container">
          <div style={{ textAlign: 'center', padding: '4rem 0' }}>
            <div style={{ fontSize: '5rem', marginBottom: '1rem' }}>❤️</div>
            <h2>Your wishlist is empty</h2>
            <p style={{ marginBottom: '2rem' }}>Save your favorite items here!</p>
            <Link to="/products" className="btn btn-primary">
              Browse Products
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="main">
      <div className="container">
        <h1 style={{ marginBottom: '2rem' }}>My Wishlist</h1>
        
        <div className="products-grid">
          {wishlist.map(product => (
            <div key={product.id} className="card">
              <div className="product-image">
                <img 
                  src={product.primary_image || 'https://via.placeholder.com/300x400'} 
                  alt={product.title}
                />
              </div>
              
              <div className="product-info">
                <div className="product-category">{product.category}</div>
                <h3 className="product-name">{product.title}</h3>
                
                <div className="product-footer" style={{ marginTop: '1rem' }}>
                  <div className="product-price">₹{product.price}</div>
                </div>
                
                <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
                  <button 
                    className="btn btn-primary"
                    onClick={() => handleMoveToCart(product)}
                    style={{ flex: 1 }}
                  >
                    Add to Cart
                  </button>
                  <button 
                    className="btn btn-outline"
                    onClick={() => removeFromWishlist(product.id)}
                    style={{ padding: '0.75rem' }}
                  >
                    🗑️
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Wishlist;
