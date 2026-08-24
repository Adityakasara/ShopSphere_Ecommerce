from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from database import get_db
from models.product import Product, Category, ProductImage
from models.order import Review
from models.user import User
from schemas.product import ProductDto, ProductRequest, ProductPageDto
from schemas.order import ReviewDto
from security import get_current_admin
import math

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("", response_model=ProductPageDto)
def get_products(
    categoryId: Optional[int] = Query(None, alias="categoryId"),
    search: Optional[str] = None,
    page: int = Query(0, ge=0),
    size: int = Query(10, ge=1),
    sortBy: str = Query("id", alias="sortBy"),
    sortOrder: str = Query("asc", alias="sortOrder"),
    db: Session = Depends(get_db)
):
    query = db.query(Product)
    if categoryId:
        query = query.filter(Product.category_id == categoryId)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%") | Product.description.ilike(f"%{search}%"))

    # Sorting
    try:
        sort_attr = getattr(Product, sortBy)
    except AttributeError:
        sort_attr = Product.id
        
    if sortOrder.lower() == "desc":
        query = query.order_by(sort_attr.desc())
    else:
        query = query.order_by(sort_attr.asc())

    total_elements = query.count()
    total_pages = math.ceil(total_elements / size) if total_elements > 0 else 0
    
    products = query.offset(page * size).limit(size).all()
    
    # Map to DTOs
    content = []
    for p in products:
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

    return {
        "content": content,
        "totalElements": total_elements,
        "totalPages": total_pages,
        "size": size,
        "number": page
    }

@router.get("/{id}", response_model=ProductDto)
def get_product(id: int, db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == id).first()
    if not p:
        raise HTTPException(status_code=404, detail=f"Product with ID {id} not found.")
    
    return {
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "price": p.price,
        "stock": p.stock,
        "categoryId": p.category.id if p.category else None,
        "categoryName": p.category.name if p.category else None,
        "images": [{"id": img.id, "imageUrl": img.image_url, "isPrimary": img.is_primary} for img in p.images]
    }

@router.post("", response_model=ProductDto)
def create_product(request: ProductRequest, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == request.categoryId).first()
    if not category:
        raise HTTPException(status_code=404, detail=f"Category with ID {request.categoryId} not found.")

    p = Product(
        name=request.name,
        description=request.description,
        price=request.price,
        stock=request.stock,
        category_id=request.categoryId
    )
    
    if request.images:
        for img in request.images:
            p.images.append(ProductImage(image_url=img.imageUrl, is_primary=img.is_primary))

    db.add(p)
    db.commit()
    db.refresh(p)
    
    return {
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "price": p.price,
        "stock": p.stock,
        "categoryId": p.category.id,
        "categoryName": p.category.name,
        "images": [{"id": img.id, "imageUrl": img.image_url, "isPrimary": img.is_primary} for img in p.images]
    }

@router.put("/{id}", response_model=ProductDto)
def update_product(id: int, request: ProductRequest, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == id).first()
    if not p:
        raise HTTPException(status_code=404, detail=f"Product with ID {id} not found.")

    category = db.query(Category).filter(Category.id == request.categoryId).first()
    if not category:
        raise HTTPException(status_code=404, detail=f"Category with ID {request.categoryId} not found.")

    p.name = request.name
    p.description = request.description
    p.price = request.price
    p.stock = request.stock
    p.category_id = request.categoryId

    # Recreate images if provided
    if request.images is not None:
        p.images.clear()
        for img in request.images:
            p.images.append(ProductImage(image_url=img.imageUrl, is_primary=img.is_primary))

    db.commit()
    db.refresh(p)

    return {
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "price": p.price,
        "stock": p.stock,
        "categoryId": p.category.id,
        "categoryName": p.category.name,
        "images": [{"id": img.id, "imageUrl": img.image_url, "isPrimary": img.is_primary} for img in p.images]
    }

@router.delete("/{id}")
def delete_product(id: int, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == id).first()
    if not p:
        raise HTTPException(status_code=404, detail=f"Product with ID {id} not found.")
    
    db.delete(p)
    db.commit()
    return {"message": "Product deleted successfully!"}

@router.get("/{productId}/reviews")
def get_product_reviews(productId: int, db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == productId).first()
    if not p:
        raise HTTPException(status_code=404, detail=f"Product with ID {productId} not found.")
    
    reviews = db.query(Review).filter(Review.product_id == productId).all()
    
    avg_rating = 0.0
    if reviews:
        avg_rating = sum(r.rating for r in reviews) / len(reviews)
        
    return {
        "reviews": [
            {
                "id": r.id,
                "username": r.user.username,
                "productId": r.product_id,
                "rating": r.rating,
                "comment": r.comment,
                "createdAt": r.created_at,
                "updatedAt": r.updated_at
            } for r in reviews
        ],
        "averageRating": avg_rating
    }
