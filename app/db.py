from sqlmodel import SQLModel, create_engine, Session

import app.user.model

engine = create_engine("sqlite:///./app.db", echo=True)
# engine 생성 - url에 있는 db에 db를 다룰 수 있도록 모델 생성 - DB를 다루는 도구
# Session - 엔진을 다루는 도구

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session