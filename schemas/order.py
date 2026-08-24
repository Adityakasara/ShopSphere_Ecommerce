from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from decimal import Decimal
from datetime import datetime

class OrderItemDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    productId: Optional[int] = Field(None, alias="productId")
    productName: Optional[str] = Field(None, alias="productName")
    quantity: int
    price: Decimal
    subtotal: Decimal

class OrderDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    userId: int = Field(..., alias="userId")
    totalPrice: Decimal = Field(..., alias="totalPrice")
    orderStatus: str = Field(..., alias="orderStatus")
    paymentStatus: str = Field(..., alias="paymentStatus")
    shippingAddress: str = Field(..., alias="shippingAddress")
    items: List[OrderItemDto]
    createdAt: datetime = Field(..., alias="createdAt")
    updatedAt: datetime = Field(..., alias="updatedAt")

class OrderRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    shippingAddress: str = Field(..., alias="shippingAddress", min_length=1)
    paymentMethod: str = Field(..., alias="paymentMethod")

class ReviewDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    username: str
    productId: int = Field(..., alias="productId")
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None
    createdAt: datetime = Field(..., alias="createdAt")
    updatedAt: datetime = Field(..., alias="updatedAt")

class ReviewRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    productId: int = Field(..., alias="productId")
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None

class AdminDashboardStatsDto(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    totalUsers: int = Field(..., alias="totalUsers")
    totalOrders: int = Field(..., alias="totalOrders")
    totalRevenue: Decimal = Field(..., alias="totalRevenue")
    totalProducts: int = Field(..., alias="totalProducts")

