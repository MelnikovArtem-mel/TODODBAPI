from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
Base = declarative_base()
class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    name = Column(String(20), nullable=False)
    email = Column(String(50), nullable=False, unique=True)
    hashed_password = Column(String(100), nullable=False)

    task = relationship('Task', back_populates='user')

class Task(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    task_name = Column(String(200), nullable=False)
    deadline = Column(DateTime, nullable=True)
    status = Column(String(20), nullable=False)

    user = relationship('User', back_populates='task')



