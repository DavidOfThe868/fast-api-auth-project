from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__="users"
    id = Column(Integer, primary_key =True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

    #Relationship
    post = relationship("Post",back_populates="author")

class Post(Base):
    __tablename__="post"
    id = Column(Integer, primary_key =True, index=True)
    title = Column(String)
    content = Column(String)
    user_id = Column(Integer,ForeignKey("users.id"))

    #relationship
    author = relationship("User",back_populates="post")