from pydantic import BaseModel, Field, ConfigDict
from typing import List
from decimal import Decimal

class CartItemDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    productId: int = Field(..., alias="productId")
    productName: str = Field(..., alias="productName")
    productPrice: Decimal = Field(..., alias="productPrice")
    quantity: int
    subtotal: Decimal

class CartDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    userId: int = Field(..., alias="userId")
    items: List[CartItemDto]
    totalPrice: Decimal = Field(..., alias="totalPrice")
    totalItems: int = Field(..., alias="totalItems")

class CartItemRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    productId: int = Field(..., alias="productId")
    quantity: int = Field(..., ge=1)

