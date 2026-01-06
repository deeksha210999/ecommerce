"""
Cart Service
Business logic for shopping cart management.
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.models.user import User
from app.schemas.cart import CartItemAdd, CartItemUpdate, CartResponse, CartItemResponse, CartItemProductResponse
from app.utils.exceptions import NotFoundError, BadRequestError


async def get_or_create_cart(db: AsyncSession, user: User) -> Cart:
    """
    Get user's cart or create one if doesn't exist.
    
    Args:
        db: Database session
        user: Current user
        
    Returns:
        User's cart
    """
    result = await db.execute(
        select(Cart)
        .where(Cart.user_id == user.id)
        .options(selectinload(Cart.items).selectinload(CartItem.product))
    )
    cart = result.scalar_one_or_none()
    
    if not cart:
        cart = Cart(user_id=user.id)
        db.add(cart)
        await db.commit()
        await db.refresh(cart)
        # Re-fetch with relationships
        result = await db.execute(
            select(Cart)
            .where(Cart.id == cart.id)
            .options(selectinload(Cart.items).selectinload(CartItem.product))
        )
        cart = result.scalar_one()
    
    return cart


def build_cart_response(cart: Cart) -> CartResponse:
    """
    Build cart response with calculated totals.
    
    Args:
        cart: Cart object with loaded items
        
    Returns:
        CartResponse with totals
    """
    items = []
    total_items = 0
    total_amount = 0
    
    for item in cart.items:
        if item.product and item.product.is_active:
            subtotal = item.product.price * item.qty
            total_items += item.qty
            total_amount += subtotal
            
            items.append(CartItemResponse(
                id=item.id,
                product_id=item.product_id,
                qty=item.qty,
                product=CartItemProductResponse(
                    id=item.product.id,
                    title=item.product.title,
                    price=item.product.price,
                    stock=item.product.stock,
                    image_url=item.product.image_url
                ),
                subtotal=subtotal
            ))
    
    return CartResponse(
        id=cart.id,
        items=items,
        total_items=total_items,
        total_amount=round(total_amount, 2),
        created_at=cart.created_at
    )


async def get_cart(db: AsyncSession, user: User) -> CartResponse:
    """
    Get user's cart with items.
    
    Args:
        db: Database session
        user: Current user
        
    Returns:
        Cart with items and totals
    """
    cart = await get_or_create_cart(db, user)
    return build_cart_response(cart)


async def add_to_cart(
    db: AsyncSession, 
    user: User, 
    data: CartItemAdd
) -> CartResponse:
    """
    Add product to cart.
    
    Args:
        db: Database session
        user: Current user
        data: Item to add
        
    Returns:
        Updated cart
        
    Raises:
        NotFoundError: If product not found
        BadRequestError: If quantity exceeds stock
    """
    # Verify product exists and is active
    result = await db.execute(
        select(Product).where(
            Product.id == data.product_id,
            Product.is_active == True
        )
    )
    product = result.scalar_one_or_none()
    
    if not product:
        raise NotFoundError("Product")
    
    cart = await get_or_create_cart(db, user)
    
    # Check if product already in cart
    existing_item = None
    for item in cart.items:
        if item.product_id == data.product_id:
            existing_item = item
            break
    
    if existing_item:
        new_qty = existing_item.qty + data.qty
        if new_qty > product.stock:
            raise BadRequestError(
                f"Cannot add {data.qty} items. Only {product.stock - existing_item.qty} more available."
            )
        existing_item.qty = new_qty
    else:
        if data.qty > product.stock:
            raise BadRequestError(f"Cannot add {data.qty} items. Only {product.stock} available.")
        
        cart_item = CartItem(
            cart_id=cart.id,
            product_id=data.product_id,
            qty=data.qty
        )
        db.add(cart_item)
    
    await db.commit()
    
    # Refresh cart with relationships
    cart = await get_or_create_cart(db, user)
    return build_cart_response(cart)


async def update_cart_item(
    db: AsyncSession,
    user: User,
    data: CartItemUpdate
) -> CartResponse:
    """
    Update cart item quantity.
    
    Args:
        db: Database session
        user: Current user
        data: Update data
        
    Returns:
        Updated cart
        
    Raises:
        NotFoundError: If cart item not found
        BadRequestError: If quantity exceeds stock
    """
    cart = await get_or_create_cart(db, user)
    
    # Find the cart item
    cart_item = None
    for item in cart.items:
        if item.id == data.item_id:
            cart_item = item
            break
    
    if not cart_item:
        raise NotFoundError("Cart item")
    
    # Check stock
    if data.qty > cart_item.product.stock:
        raise BadRequestError(
            f"Cannot set quantity to {data.qty}. Only {cart_item.product.stock} available."
        )
    
    cart_item.qty = data.qty
    await db.commit()
    
    # Refresh cart
    cart = await get_or_create_cart(db, user)
    return build_cart_response(cart)


async def remove_from_cart(
    db: AsyncSession,
    user: User,
    item_id: int
) -> CartResponse:
    """
    Remove item from cart.
    
    Args:
        db: Database session
        user: Current user
        item_id: Cart item ID to remove
        
    Returns:
        Updated cart
        
    Raises:
        NotFoundError: If cart item not found
    """
    cart = await get_or_create_cart(db, user)
    
    # Find and remove the cart item
    cart_item = None
    for item in cart.items:
        if item.id == item_id:
            cart_item = item
            break
    
    if not cart_item:
        raise NotFoundError("Cart item")
    
    await db.delete(cart_item)
    await db.commit()
    
    # Refresh cart
    cart = await get_or_create_cart(db, user)
    return build_cart_response(cart)


async def clear_cart(db: AsyncSession, cart: Cart) -> None:
    """
    Remove all items from cart.
    
    Args:
        db: Database session
        cart: Cart to clear
    """
    for item in cart.items:
        await db.delete(item)
    
    await db.commit()

