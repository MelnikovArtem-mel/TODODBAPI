from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from models import User, Task, Base

def db_connect():
    DSN = 'postgresql+psycopg2://postgres@localhost:5432/Mel_pro'
    engine = create_engine(DSN)
    Session = sessionmaker(bind=engine)
    return engine, Session

def create_db(engine):
    Base.metadata.create_all(engine)

def add_user(name, email, hashed_password):
    engine, Session = db_connect()
    session = Session()
    try:
        user = session.query(User).filter(User.email == email).first()
        if user is not None:
            return f'Пользователь с таким email уже существует: {user.id}'
        new_user = User(name=name, email=email, hashed_password=hashed_password)
        session.add(new_user)
        session.commit()
        return new_user.id
    finally:
        session.close()
def add_task(user_id, task_name, deadline, status):
    engine, Session = db_connect()
    session = Session()
    try:
        user = session.query(User).filter(User.id == user_id).first()
        if user is None:
            return f'Пользователь с таким id не найден'
        new_task = Task(user_id=user_id, task_name=task_name, deadline=deadline, status=status)
        session.add(new_task)
        session.commit()
        return new_task.id
    finally:
        session.close()

def get_tasks(user_id):
    engine, Session = db_connect()
    session = Session()
    try:
        tasks = session.query(Task).filter(Task.user_id == user_id).all()
        return tasks
    finally:
        session.close()

