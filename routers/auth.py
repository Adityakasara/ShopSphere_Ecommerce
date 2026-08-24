from datetime import datetime, timedelta, timezone
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from database import get_db
from models.user import User, Role, RefreshToken
from schemas.user import RegisterRequest, LoginRequest, JwtResponse, TokenRefreshRequest, TokenRefreshResponse, MessageResponse
from security import verify_password, get_password_hash, create_access_token, oauth2_scheme
from config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=MessageResponse)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    # Check if username or email already exists
    if db.query(User).filter(User.username == request.username).first():
        raise HTTPException(status_code=400, detail="Error: Username is already taken!")
    if db.query(User).filter(User.email == request.email).first():
        raise HTTPException(status_code=400, detail="Error: Email is already in use!")

    # Resolve roles
    user_roles = []
    if request.roles:
        for r_name in request.roles:
            role_db_name = f"ROLE_{r_name.upper()}"
            role = db.query(Role).filter(Role.name == role_db_name).first()
            if role:
                user_roles.append(role)
    else:
        role = db.query(Role).filter(Role.name == "ROLE_CUSTOMER").first()
        if role:
            user_roles.append(role)

    # Create new user
    hashed_password = get_password_hash(request.password)
    user = User(
        username=request.username,
        email=request.email,
        password=hashed_password,
        first_name=request.first_name,
        last_name=request.last_name,
        phone=request.phone
    )
    user.roles = user_roles
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "User registered successfully!"}

@router.post("/login", response_model=JwtResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == request.username).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bad credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Access Token
    access_token = create_access_token(data={"sub": user.username})

    # Refresh Token: Generate or reuse
    refresh = db.query(RefreshToken).filter(RefreshToken.user_id == user.id).first()
    expiry = datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    token_str = str(uuid.uuid4())
    
    if refresh:
        refresh.token = token_str
        refresh.expiry_date = expiry
    else:
        refresh = RefreshToken(user_id=user.id, token=token_str, expiry_date=expiry)
        db.add(refresh)
        
    db.commit()

    roles = [role.name for role in user.roles]

    return {
        "token": access_token,
        "refreshToken": refresh.token,
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "roles": roles
    }

@router.post("/refresh", response_model=TokenRefreshResponse)
def refresh_token(request: TokenRefreshRequest, db: Session = Depends(get_db)):
    refresh = db.query(RefreshToken).filter(RefreshToken.token == request.refresh_token).first()
    if not refresh or refresh.expiry_date < datetime.now(timezone.utc).replace(tzinfo=None):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Refresh token is not in database or expired!"
        )

    # Generate new access token
    access_token = create_access_token(data={"sub": refresh.user.username})
    
    # Rotate refresh token
    new_token_str = str(uuid.uuid4())
    refresh.token = new_token_str
    refresh.expiry_date = datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    db.commit()

    return {
        "accessToken": access_token,
        "refreshToken": refresh.token
    }

@router.post("/logout", response_model=MessageResponse)
def logout(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username = payload.get("sub")
        user = db.query(User).filter(User.username == username).first()
        if user:
            db.query(RefreshToken).filter(RefreshToken.user_id == user.id).delete()
            db.commit()
    except JWTError:
        pass
    return {"message": "Log out successful!"}
