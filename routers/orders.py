import uuid
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.product import Product
from models.cart import Cart, CartItem
from models.order import Order, OrderItem, Payment
from schemas.order import OrderDto, OrderRequest
from security import get_current_user
from decimal import Decimal

router = APIRouter(prefix="/orders", tags=["Orders"])

def map_order_to_dto(order: Order) -> dict:
    items = []
    for item in order.items:
        subtotal = item.price * Decimal(item.quantity)
        items.append({
            "id": item.id,
            "productId": item.product_id,
            "productName": item.product.name if item.product else "Deleted Product",
            "quantity": item.quantity,
            "price": item.price,
            "subtotal": subtotal
        })
        
    return {
        "id": order.id,
        "userId": order.user_id,
        "totalPrice": order.total_price,
        "orderStatus": order.order_status,
        "paymentStatus": order.payment_status,
        "shippingAddress": order.shipping_address,
        "items": items,
        "createdAt": order.created_at,
        "updatedAt": order.updated_at
    }

@router.post("", response_model=OrderDto)
def place_order(request: OrderRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == current_user.id).first()
    if not cart or not cart.items:
        raise HTTPException(status_code=400, detail="Cannot place order with an empty cart!")

    total_price = Decimal("0.00")
    order_items = []

    order = Order(
        user_id=current_user.id,
        total_price=Decimal("0.00"),
        order_status="PLACED",
        payment_status="PENDING",
        shipping_address=request.shippingAddress
    )

    for cart_item in cart.items:
        product = db.query(Product).with_for_update().filter(Product.id == cart_item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product with ID {cart_item.product_id} not found.")

        if product.stock < cart_item.quantity:
            db.rollback()
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for product: {product.name}. Available: {product.stock}, Requested: {cart_item.quantity}"
            )

        product.stock -= cart_item.quantity

        price = product.price
        subtotal = price * Decimal(cart_item.quantity)
        total_price += subtotal

        order_item = OrderItem(
            product_id=product.id,
            quantity=cart_item.quantity,
            price=price
        )
        order.items.append(order_item)

    order.total_price = total_price

    payment_method = request.paymentMethod.upper()
    payment_status = "PENDING"
    transaction_id = None
    
    if payment_method == "RAZORPAY":
        payment_status = "COMPLETED"
        transaction_id = "TXN-" + str(uuid.uuid4()).replace("-", "").upper()[:12]
    elif payment_method == "COD":
        payment_status = "PENDING"
    else:
        db.rollback()
        raise HTTPException(status_code=400, detail="Unsupported payment method.")

    payment = Payment(
        payment_method=payment_method,
        payment_status=payment_status,
        transaction_id=transaction_id,
        amount=total_price
    )
    order.payment = payment
    order.payment_status = payment_status

    db.add(order)

    db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()
    
    db.commit()
    db.refresh(order)

    return map_order_to_dto(order)

@router.get("", response_model=List[OrderDto])
def get_order_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    is_admin = any(role.name == "ROLE_ADMIN" for role in current_user.roles)
    
    if is_admin:
        orders = db.query(Order).all()
    else:
        orders = db.query(Order).filter(Order.user_id == current_user.id).all()
        
    return [map_order_to_dto(o) for o in orders]

@router.get("/{id}", response_model=OrderDto)
def get_order_details(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail=f"Order with ID {id} not found.")

    is_admin = any(role.name == "ROLE_ADMIN" for role in current_user.roles)
    if not is_admin and order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to view this order.")

    return map_order_to_dto(order)

@router.put("/{id}/cancel", response_model=OrderDto)
def cancel_order(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail=f"Order with ID {id} not found.")

    is_admin = any(role.name == "ROLE_ADMIN" for role in current_user.roles)
    if not is_admin and order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to cancel this order.")

    if order.order_status not in ["PENDING", "PLACED"]:
        raise HTTPException(status_code=400, detail=f"Order cannot be cancelled at status: {order.order_status}")

    for item in order.items:
        if item.product_id:
            product = db.query(Product).with_for_update().filter(Product.id == item.product_id).first()
            if product:
                product.stock += item.quantity

    order.order_status = "CANCELLED"
    if order.payment_status == "COMPLETED":
        order.payment_status = "REFUNDED"
        if order.payment:
            order.payment.payment_status = "REFUNDED"

    db.commit()
    db.refresh(order)
    return map_order_to_dto(order)
