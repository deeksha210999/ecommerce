/**
 * Admin Orders Management
 */

import React, { useState, useEffect } from 'react';
import { ordersAPI } from '../../services/api';
import Modal from '../../components/Modal';
import Pagination from '../../components/Pagination';

const ORDER_STATUSES = ['placed', 'confirmed', 'shipped', 'delivered', 'cancelled'];

const AdminOrders = () => {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [statusFilter, setStatusFilter] = useState('');
  const [modalOpen, setModalOpen] = useState(false);
  const [selectedOrder, setSelectedOrder] = useState(null);
  const [newStatus, setNewStatus] = useState('');
  const [updating, setUpdating] = useState(false);
  const [error, setError] = useState('');

  const fetchOrders = async () => {
    setLoading(true);
    try {
      const data = await ordersAPI.getAll(page, 20, statusFilter);
      setOrders(data.orders);
      setTotalPages(data.total_pages);
    } catch (error) {
      console.error('Failed to fetch orders:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOrders();
  }, [page, statusFilter]);

  const openStatusModal = (order) => {
    setSelectedOrder(order);
    setNewStatus(order.status);
    setError('');
    setModalOpen(true);
  };

  const closeModal = () => {
    setModalOpen(false);
    setSelectedOrder(null);
    setError('');
  };

  const handleStatusUpdate = async () => {
    if (!selectedOrder || newStatus === selectedOrder.status) {
      closeModal();
      return;
    }

    setUpdating(true);
    setError('');

    try {
      await ordersAPI.updateStatus(selectedOrder.id, newStatus);
      closeModal();
      fetchOrders();
    } catch (err) {
      setError(err.message || 'Failed to update status');
    } finally {
      setUpdating(false);
    }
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

  const getValidTransitions = (currentStatus) => {
    const transitions = {
      placed: ['confirmed', 'cancelled'],
      confirmed: ['shipped', 'cancelled'],
      shipped: ['delivered'],
      delivered: [],
      cancelled: []
    };
    return transitions[currentStatus] || [];
  };

  return (
    <div>
      <div className="admin-header">
        <h1>Orders</h1>
        <select
          className="form-input form-select"
          value={statusFilter}
          onChange={(e) => {
            setStatusFilter(e.target.value);
            setPage(1);
          }}
          style={{ width: '180px' }}
        >
          <option value="">All Statuses</option>
          {ORDER_STATUSES.map((status) => (
            <option key={status} value={status}>
              {status.charAt(0).toUpperCase() + status.slice(1)}
            </option>
          ))}
        </select>
      </div>

      <div className="card">
        <div className="card-body" style={{ padding: 0 }}>
          {loading ? (
            <div className="loading">
              <div className="spinner"></div>
            </div>
          ) : orders.length === 0 ? (
            <p style={{ padding: 'var(--space-5)', textAlign: 'center', color: 'var(--color-gray-500)' }}>
              No orders found
            </p>
          ) : (
            <table className="orders-table">
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Customer</th>
                  <th>Items</th>
                  <th>Total</th>
                  <th>Date</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {orders.map((order) => (
                  <tr key={order.id}>
                    <td>#{order.id}</td>
                    <td>
                      <div>
                        <div style={{ fontWeight: '500' }}>{order.user?.name}</div>
                        <div style={{ fontSize: '0.875rem', color: 'var(--color-gray-500)' }}>
                          {order.user?.email}
                        </div>
                      </div>
                    </td>
                    <td>{order.items.length} items</td>
                    <td style={{ fontWeight: '600' }}>${order.total_amount.toFixed(2)}</td>
                    <td style={{ fontSize: '0.875rem' }}>{formatDate(order.created_at)}</td>
                    <td>
                      <span className={`status-badge status-${order.status}`}>
                        {order.status}
                      </span>
                    </td>
                    <td>
                      <button 
                        className="btn btn-secondary btn-sm"
                        onClick={() => openStatusModal(order)}
                      >
                        Manage
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>

      <Pagination
        currentPage={page}
        totalPages={totalPages}
        onPageChange={setPage}
      />

      {/* Order Detail Modal */}
      <Modal
        isOpen={modalOpen}
        onClose={closeModal}
        title={`Order #${selectedOrder?.id}`}
      >
        {selectedOrder && (
          <>
            {error && <div className="alert alert-error">{error}</div>}

            <div style={{ marginBottom: 'var(--space-6)' }}>
              <h4 style={{ marginBottom: 'var(--space-2)' }}>Customer</h4>
              <p>{selectedOrder.user?.name} ({selectedOrder.user?.email})</p>
            </div>

            <div style={{ marginBottom: 'var(--space-6)' }}>
              <h4 style={{ marginBottom: 'var(--space-2)' }}>Shipping Address</h4>
              <p style={{ color: 'var(--color-gray-600)' }}>{selectedOrder.address}</p>
            </div>

            <div style={{ marginBottom: 'var(--space-6)' }}>
              <h4 style={{ marginBottom: 'var(--space-2)' }}>Items</h4>
              {selectedOrder.items.map((item) => (
                <div 
                  key={item.id}
                  style={{ 
                    display: 'flex', 
                    justifyContent: 'space-between',
                    padding: 'var(--space-2) 0',
                    borderBottom: '1px solid var(--color-gray-100)'
                  }}
                >
                  <span>{item.title} × {item.qty}</span>
                  <span style={{ fontWeight: '500' }}>${item.subtotal.toFixed(2)}</span>
                </div>
              ))}
              <div style={{ 
                display: 'flex', 
                justifyContent: 'space-between',
                padding: 'var(--space-3) 0',
                fontWeight: '700',
                fontSize: '1.125rem'
              }}>
                <span>Total</span>
                <span>${selectedOrder.total_amount.toFixed(2)}</span>
              </div>
            </div>

            <div className="form-group">
              <label className="form-label">Update Status</label>
              <select
                className="form-input form-select"
                value={newStatus}
                onChange={(e) => setNewStatus(e.target.value)}
              >
                <option value={selectedOrder.status}>
                  {selectedOrder.status.charAt(0).toUpperCase() + selectedOrder.status.slice(1)} (current)
                </option>
                {getValidTransitions(selectedOrder.status).map((status) => (
                  <option key={status} value={status}>
                    {status.charAt(0).toUpperCase() + status.slice(1)}
                  </option>
                ))}
              </select>
              {getValidTransitions(selectedOrder.status).length === 0 && (
                <small style={{ color: 'var(--color-gray-500)' }}>
                  This order cannot be updated (final state)
                </small>
              )}
            </div>

            <div style={{ display: 'flex', gap: 'var(--space-3)', justifyContent: 'flex-end' }}>
              <button className="btn btn-secondary" onClick={closeModal}>
                Close
              </button>
              {getValidTransitions(selectedOrder.status).length > 0 && (
                <button 
                  className="btn btn-primary" 
                  onClick={handleStatusUpdate}
                  disabled={updating || newStatus === selectedOrder.status}
                >
                  {updating ? 'Updating...' : 'Update Status'}
                </button>
              )}
            </div>
          </>
        )}
      </Modal>
    </div>
  );
};

export default AdminOrders;

