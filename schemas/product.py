from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from decimal import Decimal
from datetime import datetime

class ProductImageDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    imageUrl: str = Field(..., alias="imageUrl")
    isPrimary: bool = Field(..., alias="isPrimary")

class ProductImageRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    imageUrl: str = Field(..., alias="imageUrl")
    isPrimary: bool = Field(False, alias="isPrimary")

class ProductDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
    id: int
    name: str
    description: Optional[str]
    price: Decimal
    stock: int
    categoryId: Optional[int] = Field(None, alias="categoryId")
    categoryName: Optional[str] = Field(None, alias="categoryName")
    images: List[ProductImageDto]

class ProductRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    name: str = Field(..., min_length=1, max_length=150)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    categoryId: int = Field(..., alias="categoryId")
    images: Optional[List[ProductImageRequest]] = None

class CategoryDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )
    id: int
    name: str
    description: Optional[str]

class CategoryRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None

class ProductPageDto(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    content: List[ProductDto]
    totalElements: int = Field(..., alias="totalElements")
    totalPages: int = Field(..., alias="totalPages")
    size: int
    number: int

