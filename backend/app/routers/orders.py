"""
Order Routes
Order management for users and admins.
"""

from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user, get_current_admin
from app.models.user import User
from app.models.order import OrderStatus
from app.schemas.order import OrderCreate, OrderStatusUpdate, OrderResponse, OrderListResponse
from app.services import order as order_service

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/checkout", response_model=OrderResponse)
async def checkout(
    data: OrderCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Checkout and create order from cart.
    
    - Validates stock availability
    - Deducts stock atomically
    - Clears cart after successful order
    """
    return await order_service.checkout(db, user, data)


@router.get("/my-orders", response_model=OrderListResponse)
async def get_my_orders(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Get current user's order history.
    """
    return await order_service.get_user_orders(db, user, page, per_page)


@router.get("/all", response_model=OrderListResponse)
async def get_all_orders(
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    status: Optional[OrderStatus] = None,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    """
    Get all orders (admin only).
    Optionally filter by status.
    """
    return await order_service.get_all_orders(db, page, per_page, status)


@router.put("/{order_id}/status", response_model=OrderResponse)
async def update_order_status(
    order_id: int,
    data: OrderStatusUpdate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    """
    Update order status (admin only).
    
    Valid transitions:
    - PLACED → CONFIRMED or CANCELLED
    - CONFIRMED → SHIPPED or CANCELLED
    - SHIPPED → DELIVERED
    """
    return await order_service.update_order_status(db, order_id, data)

