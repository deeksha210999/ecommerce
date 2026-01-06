/**
 * Cart Page
 */

import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { ordersAPI } from '../services/api';

const API_BASE = 'http://localhost:8000';

const Cart = () => {
  const { cart, loading, updateQuantity, removeFromCart, clearCart, refreshCart } = useCart();
  const [address, setAddress] = useState('');
  const [checkingOut, setCheckingOut] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const navigate = useNavigate();

  const handleQuantityChange = async (itemId, newQty) => {
    const result = await updateQuantity(itemId, newQty);
    if (!result.success) {
      setError(result.error);
    }
  };

  const handleRemove = async (itemId) => {
    const result = await removeFromCart(itemId);
    if (!result.success) {
      setError(result.error);
    }
  };

  const handleCheckout = async (e) => {
    e.preventDefault();
    
    if (address.length < 10) {
      setError('Please enter a valid shipping address (at least 10 characters)');
      return;
    }

    setCheckingOut(true);
    setError('');

    try {
      await ordersAPI.checkout({ address });
      setSuccess('Order placed successfully!');
      clearCart();
      await refreshCart();
      
      setTimeout(() => {
        navigate('/orders');
      }, 2000);
    } catch (err) {
      setError(err.message || 'Checkout failed');
    } finally {
      setCheckingOut(false);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <div className="spinner"></div>
        </div>
      </div>
    );
  }

  if (!cart || cart.items.length === 0) {
    return (
      <div className="container">
        <div className="empty-state">
          <div className="empty-state-icon">🛒</div>
          <h3>Your cart is empty</h3>
          <p>Add some products to get started</p>
          <Link to="/" className="btn btn-primary" style={{ marginTop: 'var(--space-4)' }}>
            Continue Shopping
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="page-header">
        <h1>Shopping Cart</h1>
        <p>{cart.total_items} {cart.total_items === 1 ? 'item' : 'items'}</p>
      </div>

      {error && <div className="alert alert-error">{error}</div>}
      {success && <div className="alert alert-success">{success}</div>}

      <div className="cart-page">
        <div className="cart-items">
          {cart.items.map((item) => (
            <div key={item.id} className="cart-item">
              <div className="cart-item-image">
                {item.product.image_url ? (
                  <img src={`${API_BASE}${item.product.image_url}`} alt={item.product.title} />
                ) : (
                  <div style={{ 
                    display: 'flex', 
                    alignItems: 'center', 
                    justifyContent: 'center',
                    height: '100%',
                    fontSize: '2rem',
                    color: 'var(--color-gray-400)'
                  }}>
                    📦
                  </div>
                )}
              </div>
              
              <div className="cart-item-info">
                <h4>
                  <Link to={`/product/${item.product_id}`}>{item.product.title}</Link>
                </h4>
                <p>${item.product.price.toFixed(2)} each</p>
              </div>

              <div className="cart-item-qty">
                <button 
                  className="qty-btn"
                  onClick={() => handleQuantityChange(item.id, item.qty - 1)}
                  disabled={item.qty <= 1}
                >
                  −
                </button>
                <span className="qty-value">{item.qty}</span>
                <button 
                  className="qty-btn"
                  onClick={() => handleQuantityChange(item.id, item.qty + 1)}
                  disabled={item.qty >= item.product.stock}
                >
                  +
                </button>
                <button 
                  className="btn btn-sm btn-danger"
                  onClick={() => handleRemove(item.id)}
                  style={{ marginLeft: 'var(--space-2)' }}
                >
                  Remove
                </button>
              </div>

              <div className="cart-item-price">
                ${item.subtotal.toFixed(2)}
              </div>
            </div>
          ))}
        </div>

        <div className="cart-summary">
          <h3>Order Summary</h3>
          
          <div className="summary-row">
            <span>Subtotal</span>
            <span>${cart.total_amount.toFixed(2)}</span>
          </div>
          <div className="summary-row">
            <span>Shipping</span>
            <span>Free</span>
          </div>
          <div className="summary-row summary-total">
            <span>Total</span>
            <span>${cart.total_amount.toFixed(2)}</span>
          </div>

          <form onSubmit={handleCheckout} style={{ marginTop: 'var(--space-6)' }}>
            <div className="form-group">
              <label className="form-label">Shipping Address</label>
              <textarea
                className="form-input form-textarea"
                value={address}
                onChange={(e) => setAddress(e.target.value)}
                placeholder="Enter your full shipping address..."
                required
                minLength={10}
              />
            </div>
            
            <button 
              type="submit" 
              className="btn btn-primary btn-full btn-lg"
              disabled={checkingOut}
            >
              {checkingOut ? 'Processing...' : 'Place Order'}
            </button>
          </form>

          <Link 
            to="/" 
            style={{ 
              display: 'block', 
              textAlign: 'center', 
              marginTop: 'var(--space-4)',
              color: 'var(--color-primary-600)'
            }}
          >
            Continue Shopping
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Cart;

