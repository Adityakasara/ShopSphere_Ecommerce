from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.user import UserProfileDto, UserProfileRequest, MessageResponse
from security import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/profile", response_model=UserProfileDto)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/profile", response_model=UserProfileDto)
def update_profile(request: UserProfileRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if request.first_name is not None:
        current_user.first_name = request.first_name
    if request.last_name is not None:
        current_user.last_name = request.last_name
    if request.phone is not None:
        current_user.phone = request.phone
    if request.profile_picture_url is not None:
        current_user.profile_picture_url = request.profile_picture_url
        
    db.commit()
    db.refresh(current_user)
    return current_user

@router.delete("/profile", response_model=MessageResponse)
def delete_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.delete(current_user)
    db.commit()
    return {"message": "Account deactivated successfully!"}
