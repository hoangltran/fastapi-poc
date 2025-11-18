from enum import StrEnum, auto

from pydantic import BaseModel, EmailStr, Field
from enum import StrEnum, auto


class Gender(StrEnum):
    MALE = auto()
    FEMALE = auto()


class Customer(BaseModel):
    gender: Gender
    name: str = Field(..., max_length=256)
    email: EmailStr
    phone_number: str = Field(
        ...,
        pattern=r"^\+?[1-9]\d{7,14}$",
        description="E.164 formatted phone number",
    )
    address: str | None = None
