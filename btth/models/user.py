from sqlalchemy import Column, Integer, String

from database import Base


class UserModel(Base):

    __tablename__ = "users"

    id= Column(Integer,primary_key= True)
    email= Column(String(50),nullable=False,unique=True)
    password_hash= Column(String(255),nullable=False)

    

