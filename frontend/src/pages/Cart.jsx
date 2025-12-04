import { Link, useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';

function Cart() {
  const { cart, removeFromCart, updateQuantity, getTotal } = useCart();
  const { user } = useAuth();
  const navigate = useNavigate();

  const handleCheckout = () => {
    if (!user) {
      navigate('/login?redirect=/checkout');
    } else {
      navigate('/checkout');
    }
  };

  if (cart.length === 0) {
    return (
      <div className="main">
        <div className="container">
          <div style={{ textAlign: 'center', padding: '4rem 0' }}>
            <div style={{ fontSize: '5rem', marginBottom: '1rem' }}>🛒</div>
            <h2>Your cart is empty</h2>
            <p style={{ marginBottom: '2rem' }}>Add some products to get started!</p>
            <Link to="/shop/women" className="btn btn-primary">
              Continue Shopping
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="main">
      <div className="container">
        <h1 style={{ marginBottom: '2rem' }}>Shopping Cart</h1>
        
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 400px', gap: '2rem' }}>
          <div>
            {cart.map(item => (
              <div key={item.id} className="card" style={{ 
                display: 'flex', 
                gap: '1.5rem', 
                marginBottom: '1rem',
                alignItems: 'center'
              }}>
                <img 
                  src={item.primary_image || 'https://via.placeholder.com/150'} 
                  alt={item.title}
                  style={{ width: '120px', height: '120px', objectFit: 'cover', borderRadius: '0.5rem' }}
                />
                
                <div style={{ flex: 1 }}>
                  <h3>{item.title}</h3>
                  <p style={{ color: 'var(--gray)', marginBottom: '0.5rem' }}>{item.category}</p>
                  <p style={{ fontSize: '1.25rem', fontWeight: '700', color: 'var(--primary)' }}>
                    ₹{item.price}
                  </p>
                </div>
                
                <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <button 
                      className="btn btn-outline"
                      onClick={() => updateQuantity(item.id, item.quantity - 1)}
                      style={{ padding: '0.5rem 0.75rem' }}
                    >
                      -
                    </button>
                    <span style={{ minWidth: '40px', textAlign: 'center', fontWeight: '600' }}>
                      {item.quantity}
                    </span>
                    <button 
                      className="btn btn-outline"
                      onClick={() => updateQuantity(item.id, item.quantity + 1)}
                      style={{ padding: '0.5rem 0.75rem' }}
                    >
                      +
                    </button>
                  </div>
                  
                  <button 
                    className="btn btn-outline"
                    onClick={() => removeFromCart(item.id)}
                    style={{ padding: '0.5rem 0.75rem', color: 'var(--error)' }}
                  >
                    🗑️
                  </button>
                </div>
              </div>
            ))}
          </div>
          
          <div>
            <div className="card" style={{ position: 'sticky', top: '100px' }}>
              <h3 style={{ marginBottom: '1.5rem' }}>Order Summary</h3>
              
              <div style={{ marginBottom: '1rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span>Subtotal</span>
                  <span>₹{getTotal().toFixed(2)}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span>Shipping</span>
                  <span>{getTotal() > 500 ? 'FREE' : '₹50.00'}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span>Tax (GST 18%)</span>
                  <span>₹{(getTotal() * 0.18).toFixed(2)}</span>
                </div>
              </div>
              
              <div style={{ 
                borderTop: '2px solid var(--gray-light)', 
                paddingTop: '1rem',
                marginBottom: '1.5rem'
              }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '1.25rem', fontWeight: '700' }}>
                  <span>Total</span>
                  <span style={{ color: 'var(--primary)' }}>
                    ₹{(getTotal() + (getTotal() > 500 ? 0 : 50) + getTotal() * 0.18).toFixed(2)}
                  </span>
                </div>
              </div>
              
              <button 
                className="btn btn-primary"
                onClick={handleCheckout}
                style={{ width: '100%', marginBottom: '1rem' }}
              >
                Proceed to Checkout
              </button>
              
              <Link to="/shop/women" className="btn btn-outline" style={{ width: '100%', textAlign: 'center' }}>
                Continue Shopping
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Cart;
