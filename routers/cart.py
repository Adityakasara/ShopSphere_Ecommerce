from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.product import Product
from models.cart import Cart, CartItem
from schemas.cart import CartDto, CartItemRequest
from security import get_current_user
from decimal import Decimal

router = APIRouter(prefix="/cart", tags=["Shopping Cart"])

def get_or_create_cart(user_id: int, db: Session) -> Cart:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)
    return cart

def map_cart_to_dto(cart: Cart) -> dict:
    total_price = Decimal("0.00")
    total_items = 0
    items = []
    
    for item in cart.items:
        price = item.product.price
        subtotal = price * Decimal(item.quantity)
        total_price += subtotal
        total_items += item.quantity
        
        items.append({
            "id": item.id,
            "productId": item.product.id,
            "productName": item.product.name,
            "productPrice": price,
            "quantity": item.quantity,
            "subtotal": subtotal
        })
        
    return {
        "id": cart.id,
        "userId": cart.user_id,
        "items": items,
        "totalPrice": total_price,
        "totalItems": total_items
    }

@router.get("", response_model=CartDto)
def get_cart(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart = get_or_create_cart(current_user.id, db)
    return map_cart_to_dto(cart)

@router.post("/add", response_model=CartDto)
def add_to_cart(request: CartItemRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == request.productId).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
        
    cart = get_or_create_cart(current_user.id, db)
    
    existing = db.query(CartItem).filter(CartItem.cart_id == cart.id, CartItem.product_id == product.id).first()
    if existing:
        existing.quantity += request.quantity
    else:
        new_item = CartItem(cart_id=cart.id, product_id=product.id, quantity=request.quantity)
        db.add(new_item)
        
    db.commit()
    db.refresh(cart)
    return map_cart_to_dto(cart)

@router.put("/update", response_model=CartDto)
def update_cart_item(request: CartItemRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart = get_or_create_cart(current_user.id, db)
    existing = db.query(CartItem).filter(CartItem.cart_id == cart.id, CartItem.product_id == request.productId).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found in cart.")
        
    existing.quantity = request.quantity
    db.commit()
    db.refresh(cart)
    return map_cart_to_dto(cart)

@router.delete("/remove", response_model=CartDto)
def remove_from_cart(productId: int = Query(..., alias="productId"), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart = get_or_create_cart(current_user.id, db)
    existing = db.query(CartItem).filter(CartItem.cart_id == cart.id, CartItem.product_id == productId).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found in cart.")
        
    db.delete(existing)
    db.commit()
    db.refresh(cart)
    return map_cart_to_dto(cart)
