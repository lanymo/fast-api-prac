from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING: # 순환 import 방지
    from app.memos.model import Memo # 타입 체크할 때만 import, 실행 시에는 X

class User(SQLModel, table = True):
    id: Optional[int] = Field(default = None, primary_key = True)
    name: str
    memos: List["Memo"] = Relationship(back_populates="user") # One to Many