"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
These schemas are used for data validation in your application.

Each Pydantic model represents a collection in your database.
Model name is converted to lowercase for the collection name:
- User -> "user" collection
- Product -> "product" collection
- BlogPost -> "blogs" collection
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List

# Example schemas (replace with your own):

class User(BaseModel):
    """
    Users collection schema
    Collection name: "user" (lowercase of class name)
    """
    name: str = Field(..., description="Full name")
    email: EmailStr = Field(..., description="Email address")
    address: str = Field(..., description="Address")
    age: Optional[int] = Field(None, ge=0, le=120, description="Age in years")
    is_active: bool = Field(True, description="Whether user is active")

class Product(BaseModel):
    """
    Products collection schema
    Collection name: "product" (lowercase of class name)
    """
    title: str = Field(..., description="Product title")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., ge=0, description="Price in dollars")
    category: str = Field(..., description="Product category")
    in_stock: bool = Field(True, description="Whether product is in stock")

# Industrial Automation & Robotics Program application schema
class Application(BaseModel):
    """Applications collection schema
    Collection name: "application"
    """
    first_name: str = Field(..., min_length=1, description="Applicant first name")
    last_name: str = Field(..., min_length=1, description="Applicant last name")
    email: EmailStr = Field(..., description="Applicant email")
    phone: Optional[str] = Field(None, description="Phone number")
    experience_years: Optional[float] = Field(0, ge=0, le=50, description="Years of experience")
    interests: List[str] = Field(default_factory=list, description="Selected interests/modules")
    message: Optional[str] = Field(None, max_length=2000, description="Motivation message")
    consent: bool = Field(False, description="Marketing consent")

# Add your own schemas here:
# --------------------------------------------------

# Note: The Flames database viewer will automatically:
# 1. Read these schemas from GET /schema endpoint
# 2. Use them for document validation when creating/editing
# 3. Handle all database operations (CRUD) directly
# 4. You don't need to create any database endpoints!
