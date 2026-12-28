from pydantic import BaseModel, EmailStr, Field


class VendorCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    company_name: str = Field(max_length=150)


class VendorUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    company_name: str = Field(max_length=150)


class VendorResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    company_name: str

    model_config = {
        "from_attributes": True
    }