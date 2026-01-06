/**
 * Admin Layout
 * Sidebar navigation for admin panel
 */

import React from 'react';
import { NavLink, Outlet, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const AdminLayout = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <div className="admin-layout">
      <aside className="admin-sidebar">
        <div className="logo">ShopNest</div>
        <p style={{ color: 'var(--color-gray-400)', fontSize: '0.875rem', marginBottom: 'var(--space-6)' }}>
          Admin: {user?.name}
        </p>
        
        <nav className="admin-nav">
          <NavLink 
            to="/admin" 
            end
            className={({ isActive }) => `admin-nav-link ${isActive ? 'active' : ''}`}
          >
            📊 Dashboard
          </NavLink>
          <NavLink 
            to="/admin/categories" 
            className={({ isActive }) => `admin-nav-link ${isActive ? 'active' : ''}`}
          >
            📁 Categories
          </NavLink>
          <NavLink 
            to="/admin/products" 
            className={({ isActive }) => `admin-nav-link ${isActive ? 'active' : ''}`}
          >
            📦 Products
          </NavLink>
          <NavLink 
            to="/admin/orders" 
            className={({ isActive }) => `admin-nav-link ${isActive ? 'active' : ''}`}
          >
            🛒 Orders
          </NavLink>
        </nav>

        <div style={{ marginTop: 'auto', paddingTop: 'var(--space-8)' }}>
          <NavLink to="/" className="admin-nav-link">
            🏪 View Store
          </NavLink>
          <button 
            onClick={handleLogout}
            className="admin-nav-link"
            style={{ 
              width: '100%', 
              background: 'none', 
              border: 'none', 
              textAlign: 'left',
              cursor: 'pointer'
            }}
          >
            🚪 Logout
          </button>
        </div>
      </aside>

      <main className="admin-content">
        <Outlet />
      </main>
    </div>
  );
};

export default AdminLayout;

