import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';
import api from '../services/api';
import '../styles/Checkout.css';

function Checkout() {
  const { user } = useAuth();
  const { cart, getTotal, clearCart } = useCart();
  const navigate = useNavigate();
  
  const [currentStep, setCurrentStep] = useState(1);
  const [addresses, setAddresses] = useState([]);
  const [selectedAddress, setSelectedAddress] = useState(null);
  const [paymentMethod, setPaymentMethod] = useState('cod');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!user) {
      navigate('/login?redirect=/checkout');
      return;
    }
    
    if (cart.length === 0) {
      navigate('/cart');
      return;
    }

    loadAddresses();
  }, [user, cart, navigate]);

  const loadAddresses = async () => {
    try {
      const response = await api.get('/accounts/addresses/');
      const data = Array.isArray(response.data) ? response.data : [];
      setAddresses(data);
      
      // Auto-select default address
      const defaultAddr = data.find(addr => addr.is_default);
      if (defaultAddr) {
        setSelectedAddress(defaultAddr.id);
      }
    } catch (error) {
      console.error('Error loading addresses:', error);
      // Fallback to localStorage
      const saved = JSON.parse(localStorage.getItem('addresses') || '[]');
      setAddresses(Array.isArray(saved) ? saved : []);
    }
  };

  const calculateTotal = () => {
    const subtotal = getTotal();
    const shipping = subtotal > 500 ? 0 : 50;
    const tax = subtotal * 0.18;
    return {
      subtotal,
      shipping,
      tax,
      total: subtotal + shipping + tax
    };
  };

  const handlePlaceOrder = async () => {
    if (!selectedAddress) {
      setError('Please select a delivery address');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const orderData = {
        shipping_address: selectedAddress,
        billing_address: selectedAddress,
        payment_method: paymentMethod,
        items: cart.map(item => ({
          product_id: item.id,
          quantity: item.quantity,
          price: item.price
        }))
      };

      const response = await api.post('/orders/checkout/', orderData);
      
      // Clear cart after successful order
      clearCart();
      
      // Navigate to order confirmation
      navigate(`/order-confirmation/${response.data.order.order_id}`);
    } catch (error) {
      console.error('Order placement error:', error);
      setError(error.response?.data?.message || 'Failed to place order. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const totals = calculateTotal();

  const steps = [
    { number: 1, title: 'Address', icon: '📍' },
    { number: 2, title: 'Payment', icon: '💳' },
    { number: 3, title: 'Review', icon: '✓' }
  ];

  return (
    <div className="checkout-page">
      <div className="container">
        <h1>Checkout</h1>

        {/* Progress Steps */}
        <div className="checkout-steps">
          {steps.map(step => (
            <div
              key={step.number}
              className={`step ${currentStep >= step.number ? 'active' : ''} ${currentStep === step.number ? 'current' : ''}`}
            >
              <div className="step-icon">{step.icon}</div>
              <div className="step-title">{step.title}</div>
            </div>
          ))}
        </div>

        <div className="checkout-content">
          {/* Main Content */}
          <div className="checkout-main">
            {/* Step 1: Address Selection */}
            {currentStep === 1 && (
              <div className="checkout-section">
                <h2>Select Delivery Address</h2>
                
                {addresses.length === 0 ? (
                  <div className="empty-state">
                    <p>No saved addresses found</p>
                    <button
                      className="btn btn-primary"
                      onClick={() => navigate('/profile?tab=addresses')}
                    >
                      Add Address
                    </button>
                  </div>
                ) : (
                  <div className="address-list">
                    {addresses.map(address => (
                      <div
                        key={address.id}
                        className={`address-option ${selectedAddress === address.id ? 'selected' : ''}`}
                        onClick={() => setSelectedAddress(address.id)}
                      >
                        <input
                          type="radio"
                          name="address"
                          checked={selectedAddress === address.id}
                          onChange={() => setSelectedAddress(address.id)}
                        />
                        <div className="address-details">
                          <h4>{address.full_name}</h4>
                          <p>{address.address_line1}</p>
                          {address.address_line2 && <p>{address.address_line2}</p>}
                          <p>{address.city}, {address.state} {address.zip_code}</p>
                          <p>Phone: {address.phone}</p>
                          {address.is_default && <span className="badge">Default</span>}
                        </div>
                      </div>
                    ))}
                  </div>
                )}

                <div className="step-actions">
                  <button
                    className="btn btn-primary"
                    onClick={() => setCurrentStep(2)}
                    disabled={!selectedAddress}
                  >
                    Continue to Payment
                  </button>
                </div>
              </div>
            )}

            {/* Step 2: Payment Method */}
            {currentStep === 2 && (
              <div className="checkout-section">
                <h2>Select Payment Method</h2>
                
                <div className="payment-methods">
                  <div
                    className={`payment-option ${paymentMethod === 'cod' ? 'selected' : ''}`}
                    onClick={() => setPaymentMethod('cod')}
                  >
                    <input
                      type="radio"
                      name="payment"
                      value="cod"
                      checked={paymentMethod === 'cod'}
                      onChange={(e) => setPaymentMethod(e.target.value)}
                    />
                    <div className="payment-details">
                      <h4>💵 Cash on Delivery</h4>
                      <p>Pay when you receive your order</p>
                    </div>
                  </div>

                  <div
                    className={`payment-option ${paymentMethod === 'card' ? 'selected' : ''}`}
                    onClick={() => setPaymentMethod('card')}
                  >
                    <input
                      type="radio"
                      name="payment"
                      value="card"
                      checked={paymentMethod === 'card'}
                      onChange={(e) => setPaymentMethod(e.target.value)}
                    />
                    <div className="payment-details">
                      <h4>💳 Credit/Debit Card</h4>
                      <p>Pay securely with your card</p>
                    </div>
                  </div>

                  <div
                    className={`payment-option ${paymentMethod === 'upi' ? 'selected' : ''}`}
                    onClick={() => setPaymentMethod('upi')}
                  >
                    <input
                      type="radio"
                      name="payment"
                      value="upi"
                      checked={paymentMethod === 'upi'}
                      onChange={(e) => setPaymentMethod(e.target.value)}
                    />
                    <div className="payment-details">
                      <h4>📱 UPI</h4>
                      <p>Pay using UPI apps</p>
                    </div>
                  </div>
                </div>

                <div className="step-actions">
                  <button
                    className="btn btn-outline"
                    onClick={() => setCurrentStep(1)}
                  >
                    Back
                  </button>
                  <button
                    className="btn btn-primary"
                    onClick={() => setCurrentStep(3)}
                  >
                    Review Order
                  </button>
                </div>
              </div>
            )}

            {/* Step 3: Order Review */}
            {currentStep === 3 && (
              <div className="checkout-section">
                <h2>Review Your Order</h2>

                {error && (
                  <div className="error-message">{error}</div>
                )}

                {/* Order Items */}
                <div className="order-items">
                  <h3>Items ({cart.length})</h3>
                  {cart.map(item => (
                    <div key={item.id} className="order-item">
                      <img src={item.primary_image} alt={item.title} />
                      <div className="item-details">
                        <h4>{item.title}</h4>
                        <p>Quantity: {item.quantity}</p>
                      </div>
                      <div className="item-price">
                        ₹{(item.price * item.quantity).toFixed(2)}
                      </div>
                    </div>
                  ))}
                </div>

                {/* Delivery Address */}
                <div className="review-section">
                  <h3>Delivery Address</h3>
                  {addresses.find(a => a.id === selectedAddress) && (
                    <div className="review-address">
                      <p><strong>{addresses.find(a => a.id === selectedAddress).full_name}</strong></p>
                      <p>{addresses.find(a => a.id === selectedAddress).address_line1}</p>
                      <p>{addresses.find(a => a.id === selectedAddress).city}, {addresses.find(a => a.id === selectedAddress).state}</p>
                    </div>
                  )}
                </div>

                {/* Payment Method */}
                <div className="review-section">
                  <h3>Payment Method</h3>
                  <p>
                    {paymentMethod === 'cod' && '💵 Cash on Delivery'}
                    {paymentMethod === 'card' && '💳 Credit/Debit Card'}
                    {paymentMethod === 'upi' && '📱 UPI'}
                  </p>
                </div>

                <div className="step-actions">
                  <button
                    className="btn btn-outline"
                    onClick={() => setCurrentStep(2)}
                  >
                    Back
                  </button>
                  <button
                    className="btn btn-primary"
                    onClick={handlePlaceOrder}
                    disabled={loading}
                  >
                    {loading ? 'Placing Order...' : 'Place Order'}
                  </button>
                </div>
              </div>
            )}
          </div>

          {/* Order Summary Sidebar */}
          <div className="checkout-sidebar">
            <div className="order-summary">
              <h3>Order Summary</h3>
              
              <div className="summary-row">
                <span>Subtotal ({cart.length} items)</span>
                <span>₹{totals.subtotal.toFixed(2)}</span>
              </div>
              
              <div className="summary-row">
                <span>Shipping</span>
                <span>{totals.shipping === 0 ? 'FREE' : `₹${totals.shipping.toFixed(2)}`}</span>
              </div>
              
              <div className="summary-row">
                <span>Tax (GST 18%)</span>
                <span>₹{totals.tax.toFixed(2)}</span>
              </div>
              
              <div className="summary-divider"></div>
              
              <div className="summary-total">
                <span>Total</span>
                <span>₹{totals.total.toFixed(2)}</span>
              </div>

              {totals.shipping === 0 && (
                <div className="free-shipping-badge">
                  🎉 You're getting FREE shipping!
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Checkout;
