/**
 * Header Component
 * Main navigation header with auth status and cart icon
 */

import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';

const Header = () => {
  const { user, isAuthenticated, isAdmin, logout } = useAuth();
  const { itemCount } = useCart();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <header className="header">
      <div className="container header-content">
        <Link to="/" className="logo">ShopNest</Link>
        
        <nav className="nav">
          <Link to="/" className="nav-link">Home</Link>
          {isAuthenticated && !isAdmin && (
            <Link to="/orders" className="nav-link">My Orders</Link>
          )}
          {isAdmin && (
            <Link to="/admin" className="nav-link">Admin Panel</Link>
          )}
        </nav>

        <div className="header-actions">
          {isAuthenticated ? (
            <>
              {!isAdmin && (
                <Link to="/cart" className="cart-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <circle cx="9" cy="21" r="1" />
                    <circle cx="20" cy="21" r="1" />
                    <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6" />
                  </svg>
                  {itemCount > 0 && <span className="cart-badge">{itemCount}</span>}
                </Link>
              )}
              <span style={{ color: 'var(--color-gray-600)', fontSize: '0.875rem' }}>
                Hi, {user.name}
              </span>
              <button onClick={handleLogout} className="btn btn-secondary btn-sm">
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="btn btn-secondary btn-sm">Login</Link>
              <Link to="/signup" className="btn btn-primary btn-sm">Sign Up</Link>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;

