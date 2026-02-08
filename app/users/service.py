from sqlmodel import Session, select
from .model import User

def create_user(session, user):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def get_user_by_id(session, user_id):
    return session.get(User, user_id)

def update_user(session, user, payload):
    for key, value in payload.items():
        setattr(user, key, value) # user.name = "새 이름"
    session.commit()
    session.refresh(user)
    return user

def delete_user(session, user):
    session.delete(user)
    session.commit()


