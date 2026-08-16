from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from service.auth_service import register_user,login_user

from Schemas.auth import *
router=APIRouter(prefix='/auth',tags=['Authentication'])

@router.post('/register',response_model=UserRespone)
def register(req: RegisterUser,db: Session=Depends(get_db)):
    return register_user(req,db)

@router.post('/login',response_model=TokenRespone)
def login(req:LoginUser,db: Session=Depends(get_db)):
    return login_user(req,db)