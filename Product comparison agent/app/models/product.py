# app/models/product.py
from pydantic import BaseModel, Field, HttpUrl, field_validator
from typing import List, Optional, Literal

Category = Literal["laptop", "phone", "camera", "monitor"]

class Source(BaseModel):
    url: HttpUrl
    type: Literal["official", "datasheet", "retailer", "review"]
    note: Optional[str] = None

class Display(BaseModel):
    size_in: float
    resolution: str                 # e.g., "2560x1440"
    refresh_hz: Optional[int] = None
    panel: Optional[str] = None     # IPS/OLED/etc.

class Specs(BaseModel):
    cpu: str
    gpu: Optional[str] = None
    ram_gb: Optional[int] = None
    storage: Optional[str] = None   # e.g., "1TB NVMe" (we'll normalize)
    weight_kg: Optional[float] = None
    battery_wh: Optional[float] = None
    display: Optional[Display] = None
    ports: Optional[List[str]] = None

class Product(BaseModel):
    product_id: str
    brand: str
    model: str
    category: Category
    year: Optional[int] = None
    region_code: Optional[str] = None
    variant: Optional[str] = None
    price: Optional[float] = Field(default=None, description="in USD")
    currency: Optional[str] = "USD"
    available: Optional[bool] = True
    specs: Specs
    sources: List[Source]

    @field_validator("product_id")
    @classmethod
    def lowercase_id(cls, v: str) -> str:
        return v.lower()
