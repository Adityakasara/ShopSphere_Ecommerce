from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.product import Product
from models.order import Wishlist
from schemas.product import ProductDto
from security import get_current_user

router = APIRouter(prefix="/wishlist", tags=["Wishlist"])

@router.get("", response_model=List[ProductDto])
def get_wishlist(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    wishlist_items = db.query(Wishlist).filter(Wishlist.user_id == current_user.id).all()
    
    content = []
    for item in wishlist_items:
        p = item.product
        content.append({
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "price": p.price,
            "stock": p.stock,
            "categoryId": p.category.id if p.category else None,
            "categoryName": p.category.name if p.category else None,
            "images": [{"id": img.id, "imageUrl": img.image_url, "isPrimary": img.is_primary} for img in p.images]
        })
    return content

@router.post("")
def add_to_wishlist(productId: int = Query(..., alias="productId"), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == productId).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
        
    existing = db.query(Wishlist).filter(Wishlist.user_id == current_user.id, Wishlist.product_id == productId).first()
    if existing:
        raise HTTPException(status_code=400, detail="Product is already in the wishlist.")
        
    item = Wishlist(user_id=current_user.id, product_id=productId)
    db.add(item)
    db.commit()
    return {"message": "Product added to wishlist successfully!"}

@router.delete("/{productId}")
def remove_from_wishlist(productId: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Wishlist).filter(Wishlist.user_id == current_user.id, Wishlist.product_id == productId).first()
    if not item:
        raise HTTPException(status_code=400, detail="Product is not in the wishlist.")
        
    db.delete(item)
    db.commit()
    return {"message": "Product removed from wishlist successfully!"}
