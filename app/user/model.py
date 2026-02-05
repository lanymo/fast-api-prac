from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

#if TYPE_CHECKING:
#    from app.item.model import Item

class User(SQLModel, table=True):
    id: Optional[int] = Field(default = None, primary_key = True)
    name: str
#    items: List["Item"] = Relationship(back_populates="owner")