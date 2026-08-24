from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.product import Product
from models.order import Review
from schemas.order import ReviewDto, ReviewRequest
from security import get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("", response_model=ReviewDto)
def create_review(request: ReviewRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == request.productId).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
        
    existing = db.query(Review).filter(Review.user_id == current_user.id, Review.product_id == request.productId).first()
    if existing:
        raise HTTPException(status_code=400, detail="Product review already exists. Only 1 review per product per user is allowed.")
        
    review = Review(
        user_id=current_user.id,
        product_id=request.productId,
        rating=request.rating,
        comment=request.comment
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    
    return {
        "id": review.id,
        "username": current_user.username,
        "productId": review.product_id,
        "rating": review.rating,
        "comment": review.comment,
        "createdAt": review.created_at,
        "updatedAt": review.updated_at
    }

@router.put("/{id}", response_model=ReviewDto)
def update_review(id: int, request: ReviewRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == id).first()
    if not review:
        raise HTTPException(status_code=404, detail=f"Review with ID {id} not found.")
        
    if review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to edit this review.")
        
    review.rating = request.rating
    review.comment = request.comment
    db.commit()
    db.refresh(review)
    
    return {
        "id": review.id,
        "username": current_user.username,
        "productId": review.product_id,
        "rating": review.rating,
        "comment": review.comment,
        "createdAt": review.created_at,
        "updatedAt": review.updated_at
    }

@router.delete("/{id}")
def delete_review(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == id).first()
    if not review:
        raise HTTPException(status_code=404, detail=f"Review with ID {id} not found.")
        
    if review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to delete this review.")
        
    db.delete(review)
    db.commit()
    return {"message": "Review deleted successfully!"}
