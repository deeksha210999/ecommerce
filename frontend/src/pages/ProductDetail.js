/**
 * Product Detail Page
 */

import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { productsAPI } from '../services/api';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';

const API_BASE = 'http://localhost:8000';

const ProductDetail = () => {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);
  const [addingToCart, setAddingToCart] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });
  
  const { addToCart } = useCart();
  const { isAuthenticated, isAdmin } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProduct = async () => {
      try {
        const data = await productsAPI.getById(id);
        setProduct(data);
      } catch (error) {
        console.error('Failed to fetch product:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchProduct();
  }, [id]);

  const handleAddToCart = async () => {
    if (!isAuthenticated) {
      navigate('/login');
      return;
    }

    if (isAdmin) {
      setMessage({ type: 'error', text: 'Admins cannot add items to cart' });
      return;
    }

    setAddingToCart(true);
    setMessage({ type: '', text: '' });

    const result = await addToCart(product.id, quantity);
    
    if (result.success) {
      setMessage({ type: 'success', text: 'Added to cart!' });
      setQuantity(1);
    } else {
      setMessage({ type: 'error', text: result.error });
    }

    setAddingToCart(false);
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

  if (!product) {
    return (
      <div className="container">
        <div className="empty-state">
          <div className="empty-state-icon">😕</div>
          <h3>Product not found</h3>
          <Link to="/" className="btn btn-primary">Back to Shop</Link>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="breadcrumb">
        <Link to="/">Home</Link>
        <span>/</span>
        {product.category && (
          <>
            <span>{product.category.name}</span>
            <span>/</span>
          </>
        )}
        <span>{product.title}</span>
      </div>

      <div className="product-detail">
        <div className="product-gallery">
          {product.image_url ? (
            <img src={`${API_BASE}${product.image_url}`} alt={product.title} />
          ) : (
            <div style={{ 
              display: 'flex', 
              alignItems: 'center', 
              justifyContent: 'center',
              height: '100%',
              fontSize: '6rem',
              color: 'var(--color-gray-400)'
            }}>
              📦
            </div>
          )}
        </div>

        <div className="product-detail-info">
          {product.category && (
            <div className="product-category" style={{ marginBottom: 'var(--space-2)' }}>
              {product.category.name}
            </div>
          )}
          
          <h1>{product.title}</h1>
          
          <div className="product-detail-price">
            ${product.price.toFixed(2)}
          </div>

          {product.description && (
            <p className="product-detail-desc">{product.description}</p>
          )}

          <div className={`product-detail-stock ${product.stock === 0 ? 'out' : product.stock <= 5 ? 'low' : ''}`}>
            {product.stock === 0 
              ? '❌ Out of Stock' 
              : product.stock <= 5 
                ? `⚠️ Only ${product.stock} left in stock`
                : `✓ ${product.stock} in stock`
            }
          </div>

          {message.text && (
            <div className={`alert alert-${message.type}`} style={{ marginBottom: 'var(--space-4)' }}>
              {message.text}
            </div>
          )}

          {product.stock > 0 && !isAdmin && (
            <div className="add-to-cart-form">
              <input
                type="number"
                className="qty-input form-input"
                value={quantity}
                onChange={(e) => setQuantity(Math.max(1, Math.min(product.stock, parseInt(e.target.value) || 1)))}
                min="1"
                max={product.stock}
              />
              <button 
                className="btn btn-primary btn-lg"
                onClick={handleAddToCart}
                disabled={addingToCart}
              >
                {addingToCart ? 'Adding...' : 'Add to Cart'}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ProductDetail;

