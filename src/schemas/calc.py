from decimal import Decimal
from typing import List

from pydantic import BaseModel, Field, validator


class MaterialInput(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    qty: Decimal = Field(..., gt=0)
    price_rub: Decimal = Field(..., gt=0)

    @validator("qty", "price_rub", pre=True)
    def normalize_decimal(cls, value):
        return Decimal(str(value))


class CalcRequest(BaseModel):
    materials: List[MaterialInput] = Field(..., min_items=1)


class CalcResponse(BaseModel):
    total_cost_rub: Decimal

    @validator("total_cost_rub", pre=True)
    def normalize_total(cls, value):
        return Decimal(str(value))

    class Config:
        json_encoders = {Decimal: lambda v: str(v)}
