from fastapi import APIRouter, HTTPException, Depends 
from sqlmodel import Session
from app.db import get_session  
from .model import User
from .service import create_user, get_user_by_id, update_user, delete_user

router = APIRouter(prefix="/user", tags=["user"])

# 회원가입
@router.post("/", response_model = User) # response_model = User 응답 형태 USer
def create(user: User, session: Session = Depends(get_session)): 
    return create_user(session, user)

# 유저 정보 조회
@router.get("/{user_id}", response_model = User)
def get_user_info(user_id: int, session: Session = Depends(get_session)):
    user = get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 회원 정보 수정
@router.put("/{user_id}", response_model = User)
def update(user_id: int, payload: User, session: Session = Depends(get_session)):
    user = get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return update_user(session, user, payload.model_dump(exclude={"id"}))

@router.delete("/{user_id}", status_code = 204)
def delete(user_id: int, session: Session = Depends(get_session)):
    user = get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    delete_user(session, user)
