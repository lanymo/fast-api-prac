from sqlmodel import Session, select
from .model import User


def create_user(session, user):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def get_users(session):
    return session.exec(select(User)).all()

def get_user_by_id(session, user_id):
    return session.get(User, user_id)