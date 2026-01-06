/**
 * Cart Context
 * Manages shopping cart state across the application
 */

import React, { createContext, useContext, useState, useEffect, useCallback } from 'react';
import { cartAPI } from '../services/api';
import { useAuth } from './AuthContext';

const CartContext = createContext(null);

export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within CartProvider');
  }
  return context;
};

export const CartProvider = ({ children }) => {
  const [cart, setCart] = useState(null);
  const [loading, setLoading] = useState(false);
  const { isAuthenticated, user } = useAuth();

  // Fetch cart when user logs in
  const fetchCart = useCallback(async () => {
    if (!isAuthenticated || user?.role === 'admin') return;
    
    setLoading(true);
    try {
      const data = await cartAPI.get();
      setCart(data);
    } catch (error) {
      console.error('Failed to fetch cart:', error);
    } finally {
      setLoading(false);
    }
  }, [isAuthenticated, user]);

  useEffect(() => {
    fetchCart();
  }, [fetchCart]);

  // Clear cart when user logs out
  useEffect(() => {
    if (!isAuthenticated) {
      setCart(null);
    }
  }, [isAuthenticated]);

  const addToCart = async (productId, qty = 1) => {
    try {
      const data = await cartAPI.add({ product_id: productId, qty });
      setCart(data);
      return { success: true };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const updateQuantity = async (itemId, qty) => {
    try {
      const data = await cartAPI.update({ item_id: itemId, qty });
      setCart(data);
      return { success: true };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const removeFromCart = async (itemId) => {
    try {
      const data = await cartAPI.remove(itemId);
      setCart(data);
      return { success: true };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const clearCart = () => {
    setCart({ ...cart, items: [], total_items: 0, total_amount: 0 });
  };

  const itemCount = cart?.total_items || 0;
  const totalAmount = cart?.total_amount || 0;

  return (
    <CartContext.Provider
      value={{
        cart,
        loading,
        itemCount,
        totalAmount,
        addToCart,
        updateQuantity,
        removeFromCart,
        clearCart,
        refreshCart: fetchCart,
      }}
    >
      {children}
    </CartContext.Provider>
  );
};

