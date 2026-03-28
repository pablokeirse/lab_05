from decimal import Decimal
from typing import Optional
from sqlmodel import Field, SQLModel

class BirdsBase(SQLModel):
    nickname: str
    ringcode: str
    age: int
    species_id: int

class Birds(BirdsBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class BirdsCreate(BirdsBase):
    pass