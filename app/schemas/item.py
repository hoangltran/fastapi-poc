from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: str | None = None


class ItemCreate(ItemBase):
    pass


class ItemResponse(ItemBase):
    id: int

    class Config:
        from_attributes = True
