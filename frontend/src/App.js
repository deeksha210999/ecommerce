/**
 * Main App Component
 * Handles routing and layout
 */

import React from 'react';
import { Routes, Route } from 'react-router-dom';

// Layout Components
import Header from './components/Header';
import { UserRoute, AdminRoute } from './components/ProtectedRoute';

// Public Pages
import Home from './pages/Home';
import Login from './pages/Login';
import Signup from './pages/Signup';
import ProductDetail from './pages/ProductDetail';

// User Pages
import Cart from './pages/Cart';
import Orders from './pages/Orders';

// Admin Pages
import AdminLayout from './pages/admin/AdminLayout';
import Dashboard from './pages/admin/Dashboard';
import Categories from './pages/admin/Categories';
import Products from './pages/admin/Products';
import AdminOrders from './pages/admin/AdminOrders';

function App() {
  return (
    <div className="app-layout">
      <Routes>
        {/* Admin Routes - No Header */}
        <Route
          path="/admin"
          element={
            <AdminRoute>
              <AdminLayout />
            </AdminRoute>
          }
        >
          <Route index element={<Dashboard />} />
          <Route path="categories" element={<Categories />} />
          <Route path="products" element={<Products />} />
          <Route path="orders" element={<AdminOrders />} />
        </Route>

        {/* Public and User Routes - With Header */}
        <Route
          path="/*"
          element={
            <>
              <Header />
              <main className="main-content">
                <Routes>
                  {/* Public Routes */}
                  <Route path="/" element={<Home />} />
                  <Route path="/login" element={<Login />} />
                  <Route path="/signup" element={<Signup />} />
                  <Route path="/product/:id" element={<ProductDetail />} />

                  {/* Protected User Routes */}
                  <Route
                    path="/cart"
                    element={
                      <UserRoute>
                        <Cart />
                      </UserRoute>
                    }
                  />
                  <Route
                    path="/orders"
                    element={
                      <UserRoute>
                        <Orders />
                      </UserRoute>
                    }
                  />
                </Routes>
              </main>
            </>
          }
        />
      </Routes>
    </div>
  );
}

export default App;

