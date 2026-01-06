/**
 * User Orders Page
 */

import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { ordersAPI } from '../services/api';
import Pagination from '../components/Pagination';

const Orders = () => {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  useEffect(() => {
    const fetchOrders = async () => {
      setLoading(true);
      try {
        const data = await ordersAPI.getMyOrders(page);
        setOrders(data.orders);
        setTotalPages(data.total_pages);
      } catch (error) {
        console.error('Failed to fetch orders:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchOrders();
  }, [page]);

  const getStatusBadgeClass = (status) => {
    return `status-badge status-${status}`;
  };

  const formatDate = (dateStr) => {
    return new Date(dateStr).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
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

  return (
    <div className="container">
      <div className="page-header">
        <h1>My Orders</h1>
        <p>Track your order history</p>
      </div>

      {orders.length === 0 ? (
        <div className="empty-state">
          <div className="empty-state-icon">📋</div>
          <h3>No orders yet</h3>
          <p>Start shopping to see your orders here</p>
          <Link to="/" className="btn btn-primary" style={{ marginTop: 'var(--space-4)' }}>
            Start Shopping
          </Link>
        </div>
      ) : (
        <>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 'var(--space-6)' }}>
            {orders.map((order) => (
              <div key={order.id} className="card">
                <div className="card-header" style={{ 
                  display: 'flex', 
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  flexWrap: 'wrap',
                  gap: 'var(--space-4)'
                }}>
                  <div>
                    <h4 style={{ marginBottom: 'var(--space-1)' }}>Order #{order.id}</h4>
                    <p style={{ color: 'var(--color-gray-500)', fontSize: '0.875rem' }}>
                      {formatDate(order.created_at)}
                    </p>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-4)' }}>
                    <span className={getStatusBadgeClass(order.status)}>
                      {order.status}
                    </span>
                    <span style={{ fontWeight: '700', fontSize: '1.125rem' }}>
                      ${order.total_amount.toFixed(2)}
                    </span>
                  </div>
                </div>
                
                <div className="card-body">
                  <div style={{ marginBottom: 'var(--space-4)' }}>
                    <strong>Shipping Address:</strong>
                    <p style={{ color: 'var(--color-gray-600)', marginTop: 'var(--space-1)' }}>
                      {order.address}
                    </p>
                  </div>

                  <div>
                    <strong>Items:</strong>
                    <div style={{ marginTop: 'var(--space-2)' }}>
                      {order.items.map((item) => (
                        <div 
                          key={item.id}
                          style={{ 
                            display: 'flex', 
                            justifyContent: 'space-between',
                            padding: 'var(--space-2) 0',
                            borderBottom: '1px solid var(--color-gray-100)'
                          }}
                        >
                          <span>
                            {item.title} × {item.qty}
                          </span>
                          <span style={{ fontWeight: '500' }}>
                            ${item.subtotal.toFixed(2)}
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>

          <Pagination
            currentPage={page}
            totalPages={totalPages}
            onPageChange={setPage}
          />
        </>
      )}
    </div>
  );
};

export default Orders;

