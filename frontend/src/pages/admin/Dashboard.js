/**
 * Admin Dashboard
 */

import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { categoriesAPI, ordersAPI } from '../../services/api';

const Dashboard = () => {
  const [stats, setStats] = useState({
    categories: 0,
    orders: 0,
    recentOrders: []
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const [categories, ordersData] = await Promise.all([
          categoriesAPI.getAll(),
          ordersAPI.getAll(1, 5)
        ]);

        setStats({
          categories: categories.length,
          orders: ordersData.total,
          recentOrders: ordersData.orders
        });
      } catch (error) {
        console.error('Failed to fetch stats:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, []);

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div>
      <div className="admin-header">
        <h1>Dashboard</h1>
      </div>

      {/* Stats Cards */}
      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
        gap: 'var(--space-6)',
        marginBottom: 'var(--space-8)'
      }}>
        <div className="card" style={{ padding: 'var(--space-6)' }}>
          <p style={{ color: 'var(--color-gray-500)', marginBottom: 'var(--space-2)' }}>
            Categories
          </p>
          <h2 style={{ fontSize: '2rem' }}>{stats.categories}</h2>
        </div>
        
        <div className="card" style={{ padding: 'var(--space-6)' }}>
          <p style={{ color: 'var(--color-gray-500)', marginBottom: 'var(--space-2)' }}>
            Total Orders
          </p>
          <h2 style={{ fontSize: '2rem' }}>{stats.orders}</h2>
        </div>
      </div>

      {/* Recent Orders */}
      <div className="card">
        <div className="card-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <h3>Recent Orders</h3>
          <Link to="/admin/orders" className="btn btn-secondary btn-sm">
            View All
          </Link>
        </div>
        <div className="card-body" style={{ padding: 0 }}>
          {stats.recentOrders.length === 0 ? (
            <p style={{ padding: 'var(--space-5)', textAlign: 'center', color: 'var(--color-gray-500)' }}>
              No orders yet
            </p>
          ) : (
            <table className="orders-table">
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Customer</th>
                  <th>Amount</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {stats.recentOrders.map((order) => (
                  <tr key={order.id}>
                    <td>#{order.id}</td>
                    <td>{order.user?.name || 'N/A'}</td>
                    <td>${order.total_amount.toFixed(2)}</td>
                    <td>
                      <span className={`status-badge status-${order.status}`}>
                        {order.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

