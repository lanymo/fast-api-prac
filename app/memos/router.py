from fastapi import APIRouter, HTTPException, Depends # Depends: 의존성 주입(@Autowired)
from sqlmodel import Session
from app.db import get_session  # get_session 절대 경로 import -> 같은 session 공유하도록
from .model import Memo
from .service import create_memo, get_memos_by_user, get_memo_by_id, update_memo, delete_memo

router = APIRouter(prefix="/memos", tags=["memo"])

# 단건 메모 작성
@router.post("/", response_model = Memo) # response_model = Memo; 응답 형태를 Memo로 지정
def create(memo: Memo, session: Session = Depends(get_session)): # memo -> body를 memo 모델로
                                                                 # Depends -> DB Session 자동 주입
    return create_memo(session, memo)

# 전체 메모 조회 (user 본인)
@router.get("/", response_model = list[Memo])
def get_all(user_id: int, session: Session = Depends(get_session)):
    return get_memos_by_user(session, user_id)

# 단건 메모 조회
@router.get("/{memo_id}", response_model = Memo)
def get_one(memo_id: int, session: Session = Depends(get_session)):
    memo = get_memo_by_id(session, memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return memo

# 메모 수정
@router.put("/{memo_id}", response_model = Memo)
def update(memo_id: int, payload: Memo, session: Session = Depends(get_session)):
    memo = get_memo_by_id(session, memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return update_memo(session, memo, payload.model_dump(exclude={"id"}))

# 메모 삭제
@router.delete("/{memo_id}", status_code=204)
def delete(memo_id: int, session: Session = Depends(get_session)):
    memo = get_memo_by_id(session, memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    delete_memo(session, memo)
