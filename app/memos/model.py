from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from datetime import date


if TYPE_CHECKING: # 순환 import 방지
    from app.users.model import User # 타입 체크할 때만 import, 실행 시에는 X

class Memo(SQLModel, table = True):
    id: Optional[int] = Field(default = None, primary_key = True)
    title: str = Field(..., min_length=1, example="스페인 여행 1일차")
    content: str = Field(..., example="day 01 - short memo")
    location: str = Field(..., example="Granada, alhambra palace")
    country: Optional[str] = None
    travel_date: date
    image_url: Optional[str] = None
    user_id: int = Field(foreign_key="user.id") # FK 설정
    user: Optional["User"] = Relationship(back_populates="memos")

    # back_populates: 양방향 연결 생성
    # user 조회 -> memo 목록 조회
    # memo 조회 -> user 자동으로 조회