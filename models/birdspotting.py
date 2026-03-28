from decimal import Decimal
from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import datetime

class BirdspottingBase(SQLModel):
    id: int
    bird_id: int
    spotted_at: datetime
    location: str
    observer_name: str
    notes: str

class Birdspotting(BirdspottingBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class BirdspottingCreate(BirdspottingBase):
    pass