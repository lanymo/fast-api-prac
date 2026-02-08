from sqlmodel import Session, select # Session: DB 연결 세션, SELECT 쿼리
from .model import Memo # Memo import

def create_memo(session, memo):
    session.add(memo) # INSERT 준비 (영속성 컨텍스트)
    session.commit() # 실제 DB 반영 (트랜잭션 커밋)
    session.refresh(memo) # DB에서 다시 읽어옴 (auto-generated 반영)
    return memo

def get_memos_by_user(session, user_id): # exec -> 쿼리 빌드해서 실행 (SQL문, 조건 검색, 여러 건 조회)
    return session.exec(select(Memo).where(Memo.user_id == user_id)).all()

def get_memo_by_id(session, memo_id):
    return session.get(Memo, memo_id) # PK로 바로 조회(단건 조회 단축 메서드 get)

def update_memo(session, memo, payload): # payload: {"title": "새 제목", "content": "새 내용"}
    for key, value in payload.items():
        setattr(memo, key, value) # memo.title = value 같은 효과
    session.commit()
    session.refresh(memo)
    return memo

def delete_memo(session, memo):
    session.delete(memo) # DELETE FROM memo WHERE id = ?
    session.commit()