from pydantic import BaseModel, Field

class ProductInfo(BaseModel):
    product: str = Field(description="Name of the product")
    quantity: int = Field(gt=0, description="Number of products purchased")
    unit_price: float = Field(ge=0, description="Price per product")
    total_price: float = Field(ge=0, description="Total purchase price")
    currency: str = Field(description="Currency code, such as EUR")