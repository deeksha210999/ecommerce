/**
 * Home Page
 * Displays categories and products
 */

import React, { useState, useEffect } from 'react';
import { categoriesAPI, productsAPI } from '../services/api';
import ProductCard from '../components/ProductCard';
import Pagination from '../components/Pagination';

const Home = () => {
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  // Fetch categories on mount
  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const data = await categoriesAPI.getAll();
        setCategories(data);
        if (data.length > 0) {
          setSelectedCategory(data[0]);
        }
      } catch (error) {
        console.error('Failed to fetch categories:', error);
      }
    };
    fetchCategories();
  }, []);

  // Fetch products when category changes
  useEffect(() => {
    const fetchProducts = async () => {
      if (!selectedCategory) return;
      
      setLoading(true);
      try {
        const data = await productsAPI.getByCategory(selectedCategory.id, page);
        setProducts(data.products);
        setTotalPages(data.total_pages);
      } catch (error) {
        console.error('Failed to fetch products:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchProducts();
  }, [selectedCategory, page]);

  const handleCategoryChange = (category) => {
    setSelectedCategory(category);
    setPage(1);
  };

  return (
    <div className="container">
      {/* Hero Section */}
      <div className="page-header" style={{ textAlign: 'center', marginBottom: 'var(--space-10)' }}>
        <h1 style={{ fontSize: '2.5rem', marginBottom: 'var(--space-3)' }}>
          Welcome to ShopNest
        </h1>
        <p style={{ fontSize: '1.125rem', color: 'var(--color-gray-500)' }}>
          Discover amazing products at great prices
        </p>
      </div>

      {/* Category Tabs */}
      {categories.length > 0 && (
        <div style={{ 
          display: 'flex', 
          gap: 'var(--space-2)', 
          marginBottom: 'var(--space-8)',
          overflowX: 'auto',
          paddingBottom: 'var(--space-2)'
        }}>
          {categories.map((category) => (
            <button
              key={category.id}
              onClick={() => handleCategoryChange(category)}
              className={`btn ${selectedCategory?.id === category.id ? 'btn-primary' : 'btn-secondary'}`}
            >
              {category.name}
            </button>
          ))}
        </div>
      )}

      {/* Products Grid */}
      {loading ? (
        <div className="loading">
          <div className="spinner"></div>
        </div>
      ) : products.length > 0 ? (
        <>
          <div className="products-grid">
            {products.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
          <Pagination
            currentPage={page}
            totalPages={totalPages}
            onPageChange={setPage}
          />
        </>
      ) : (
        <div className="empty-state">
          <div className="empty-state-icon">📦</div>
          <h3>No products found</h3>
          <p>Check back later for new arrivals</p>
        </div>
      )}
    </div>
  );
};

export default Home;

