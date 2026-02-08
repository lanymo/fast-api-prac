from sqlmodel import SQLModel, create_engine, Session

import app.users.model # users 모델 등록
import app.memos.model # memos 모델 등록

# DB 엔진 생성 - echo=True -> SQL 쿼리 로그 출력
engine = create_engine("sqlite:///./app.db", echo = True)

# @Autowired DataSource처럼 Depends()로 라우터에 주입 
def get_session():
    with Session(engine) as session:
        yield session

# 앱 시작 시 호출 -> 모델에 정의된 테이블 생성
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)