from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.product import Product
from models.order import Order
from schemas.order import AdminDashboardStatsDto, OrderDto
from security import get_current_admin
from decimal import Decimal
from routers.orders import map_order_to_dto

router = APIRouter(prefix="/admin/dashboard", tags=["Admin Dashboard"])

@router.get("/stats", response_model=AdminDashboardStatsDto)
def get_stats(admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    total_users = db.query(User).count()
    total_orders = db.query(Order).count()
    total_products = db.query(Product).count()
    
    orders = db.query(Order).filter(Order.payment_status == "COMPLETED").all()
    total_revenue = sum(o.total_price for o in orders) if orders else Decimal("0.00")
    
    return {
        "totalUsers": total_users,
        "totalOrders": total_orders,
        "totalRevenue": total_revenue,
        "totalProducts": total_products
    }

@router.get("/recent-orders", response_model=List[OrderDto])
def get_recent_orders(admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    orders = db.query(Order).order_by(Order.created_at.desc()).limit(10).all()
    return [map_order_to_dto(o) for o in orders]
