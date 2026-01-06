"""
Order Service
Business logic for order management and checkout.
"""

from math import ceil
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.models.order import Order, OrderItem, OrderStatus
from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.models.user import User
from app.schemas.order import (
    OrderCreate, 
    OrderStatusUpdate, 
    OrderResponse, 
    OrderItemResponse,
    OrderListResponse,
    OrderUserResponse
)
from app.utils.exceptions import NotFoundError, BadRequestError, InsufficientStockError
from app.services.cart import get_or_create_cart, clear_cart


def build_order_response(order: Order, include_user: bool = False) -> OrderResponse:
    """
    Build order response with item subtotals.
    
    Args:
        order: Order object with loaded items
        include_user: Include user info (for admin)
        
    Returns:
        OrderResponse with items
    """
    items = []
    for item in order.items:
        items.append(OrderItemResponse(
            id=item.id,
            product_id=item.product_id,
            title=item.title,
            price_at_purchase=item.price_at_purchase,
            qty=item.qty,
            subtotal=round(item.price_at_purchase * item.qty, 2)
        ))
    
    response = OrderResponse(
        id=order.id,
        user_id=order.user_id,
        total_amount=order.total_amount,
        status=order.status,
        address=order.address,
        items=items,
        created_at=order.created_at
    )
    
    if include_user and order.user:
        response.user = OrderUserResponse(
            id=order.user.id,
            name=order.user.name,
            email=order.user.email
        )
    
    return response


async def checkout(
    db: AsyncSession,
    user: User,
    data: OrderCreate
) -> OrderResponse:
    """
    Process checkout and create order.
    Uses database transaction to ensure atomicity.
    
    Args:
        db: Database session
        user: Current user
        data: Checkout data
        
    Returns:
        Created order
        
    Raises:
        BadRequestError: If cart is empty
        InsufficientStockError: If product stock is insufficient
    """
    # Get user's cart with items
    cart = await get_or_create_cart(db, user)
    
    if not cart.items:
        raise BadRequestError("Cart is empty")
    
    # Validate stock and calculate total
    total_amount = 0
    order_items = []
    
    for cart_item in cart.items:
        # Re-fetch product for latest stock info
        result = await db.execute(
            select(Product).where(
                Product.id == cart_item.product_id,
                Product.is_active == True
            )
        )
        product = result.scalar_one_or_none()
        
        if not product:
            raise BadRequestError(f"Product '{cart_item.product.title}' is no longer available")
        
        if cart_item.qty > product.stock:
            raise InsufficientStockError(product.title, product.stock)
        
        # Calculate subtotal
        subtotal = product.price * cart_item.qty
        total_amount += subtotal
        
        # Prepare order item
        order_items.append({
            "product_id": product.id,
            "title": product.title,
            "price_at_purchase": product.price,
            "qty": cart_item.qty
        })
        
        # Deduct stock atomically
        product.stock -= cart_item.qty
    
    # Create order
    order = Order(
        user_id=user.id,
        total_amount=round(total_amount, 2),
        status=OrderStatus.PLACED,
        address=data.address
    )
    
    db.add(order)
    await db.flush()  # Get order ID without committing
    
    # Create order items
    for item_data in order_items:
        order_item = OrderItem(
            order_id=order.id,
            **item_data
        )
        db.add(order_item)
    
    # Clear cart
    await clear_cart(db, cart)
    
    # Commit transaction
    await db.commit()
    
    # Refresh order with items
    result = await db.execute(
        select(Order)
        .where(Order.id == order.id)
        .options(selectinload(Order.items))
    )
    order = result.scalar_one()
    
    return build_order_response(order)


async def get_user_orders(
    db: AsyncSession,
    user: User,
    page: int = 1,
    per_page: int = 10
) -> OrderListResponse:
    """
    Get paginated orders for a user.
    
    Args:
        db: Database session
        user: Current user
        page: Page number
        per_page: Items per page
        
    Returns:
        Paginated order list
    """
    # Count total orders
    count_result = await db.execute(
        select(func.count(Order.id)).where(Order.user_id == user.id)
    )
    total = count_result.scalar()
    
    # Fetch orders
    offset = (page - 1) * per_page
    result = await db.execute(
        select(Order)
        .where(Order.user_id == user.id)
        .options(selectinload(Order.items))
        .order_by(Order.created_at.desc())
        .offset(offset)
        .limit(per_page)
    )
    orders = result.scalars().all()
    
    return OrderListResponse(
        orders=[build_order_response(o) for o in orders],
        total=total,
        page=page,
        per_page=per_page,
        total_pages=ceil(total / per_page) if total > 0 else 1
    )


async def get_all_orders(
    db: AsyncSession,
    page: int = 1,
    per_page: int = 20,
    status: OrderStatus = None
) -> OrderListResponse:
    """
    Get all orders (admin only).
    
    Args:
        db: Database session
        page: Page number
        per_page: Items per page
        status: Optional status filter
        
    Returns:
        Paginated order list with user info
    """
    # Build query
    base_query = select(Order)
    count_query = select(func.count(Order.id))
    
    if status:
        base_query = base_query.where(Order.status == status)
        count_query = count_query.where(Order.status == status)
    
    # Count total
    count_result = await db.execute(count_query)
    total = count_result.scalar()
    
    # Fetch orders
    offset = (page - 1) * per_page
    result = await db.execute(
        base_query
        .options(
            selectinload(Order.items),
            selectinload(Order.user)
        )
        .order_by(Order.created_at.desc())
        .offset(offset)
        .limit(per_page)
    )
    orders = result.scalars().all()
    
    return OrderListResponse(
        orders=[build_order_response(o, include_user=True) for o in orders],
        total=total,
        page=page,
        per_page=per_page,
        total_pages=ceil(total / per_page) if total > 0 else 1
    )


async def update_order_status(
    db: AsyncSession,
    order_id: int,
    data: OrderStatusUpdate
) -> OrderResponse:
    """
    Update order status (admin only).
    
    Args:
        db: Database session
        order_id: Order ID
        data: Status update data
        
    Returns:
        Updated order
        
    Raises:
        NotFoundError: If order not found
        BadRequestError: If status transition invalid
    """
    result = await db.execute(
        select(Order)
        .where(Order.id == order_id)
        .options(
            selectinload(Order.items),
            selectinload(Order.user)
        )
    )
    order = result.scalar_one_or_none()
    
    if not order:
        raise NotFoundError("Order")
    
    # Validate status transition
    valid_transitions = {
        OrderStatus.PLACED: [OrderStatus.CONFIRMED, OrderStatus.CANCELLED],
        OrderStatus.CONFIRMED: [OrderStatus.SHIPPED, OrderStatus.CANCELLED],
        OrderStatus.SHIPPED: [OrderStatus.DELIVERED],
        OrderStatus.DELIVERED: [],
        OrderStatus.CANCELLED: []
    }
    
    if data.status not in valid_transitions.get(order.status, []):
        raise BadRequestError(
            f"Cannot change status from '{order.status.value}' to '{data.status.value}'"
        )
    
    # If cancelling, restore stock
    if data.status == OrderStatus.CANCELLED:
        for item in order.items:
            product_result = await db.execute(
                select(Product).where(Product.id == item.product_id)
            )
            product = product_result.scalar_one_or_none()
            if product:
                product.stock += item.qty
    
    order.status = data.status
    await db.commit()
    await db.refresh(order)
    
    return build_order_response(order, include_user=True)

