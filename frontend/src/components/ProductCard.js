/**
 * Product Card Component
 * Displays product in grid layout
 */

import React from 'react';
import { Link } from 'react-router-dom';

const API_BASE = 'http://localhost:8000';

const ProductCard = ({ product }) => {
  const getStockClass = () => {
    if (product.stock === 0) return 'out';
    if (product.stock <= 5) return 'low';
    return '';
  };

  const getStockText = () => {
    if (product.stock === 0) return 'Out of Stock';
    if (product.stock <= 5) return `Only ${product.stock} left`;
    return `${product.stock} in stock`;
  };

  return (
    <Link to={`/product/${product.id}`} className="product-card">
      <div className="product-image">
        {product.image_url ? (
          <img 
            src={`${API_BASE}${product.image_url}`} 
            alt={product.title} 
          />
        ) : (
          <span className="product-image-placeholder">📦</span>
        )}
      </div>
      <div className="product-info">
        {product.category && (
          <div className="product-category">{product.category.name}</div>
        )}
        <h3 className="product-title">{product.title}</h3>
        <div className="product-price">${product.price.toFixed(2)}</div>
        <div className={`product-stock ${getStockClass()}`}>
          {getStockText()}
        </div>
      </div>
    </Link>
  );
};

export default ProductCard;

