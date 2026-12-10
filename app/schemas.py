from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class AccountCreate(BaseModel):
    owner: str = Field(min_length=2, max_length=120)
    account_number: str = Field(min_length=5, max_length=34)
    currency: str = Field(default="EUR", min_length=3, max_length=3)
    initial_balance: Decimal = Field(default=Decimal("0.00"), ge=0, max_digits=12, decimal_places=2)

    @field_validator("currency")
    @classmethod
    def uppercase_currency(cls, value: str) -> str:
        return value.upper()

class AccountUpdate(BaseModel):
    owner: str | None = Field(default=None, min_length=2, max_length=120)

class AccountRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    owner: str
    account_number: str
    currency: str
    balance: Decimal
    created_at: datetime

class MovementCreate(BaseModel):
    movement_type: Literal["deposit", "withdrawal"]
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    description: str | None = Field(default=None, max_length=250)

class MovementRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    account_id: int
    movement_type: str
    amount: Decimal
    description: str | None
    created_at: datetime
