from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from app.user.model import User

class Item(SQLModel, table=True):
    id: Optional[int] = Field(default = None, primary_key = True)
    name: str
    price: int
    
    owner_id: Optional[int] = Field(default = None, foreign_key = "user.id")
    owner: Optional["User"] = Relationship(back_populates="items")