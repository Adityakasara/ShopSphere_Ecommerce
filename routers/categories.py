from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.product import Category
from models.user import User
from schemas.product import CategoryDto, CategoryRequest
from security import get_current_admin

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("", response_model=List[CategoryDto])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

@router.post("", response_model=CategoryDto)
def create_category(request: CategoryRequest, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    existing = db.query(Category).filter(Category.name == request.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category name already exists.")
        
    category = Category(name=request.name, description=request.description)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.put("/{id}", response_model=CategoryDto)
def update_category(id: int, request: CategoryRequest, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail=f"Category with ID {id} not found.")
        
    category.name = request.name
    category.description = request.description
    db.commit()
    db.refresh(category)
    return category

@router.delete("/{id}")
def delete_category(id: int, admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail=f"Category with ID {id} not found.")
        
    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully!"}
