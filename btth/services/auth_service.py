from Schemas.auth import *
from models.user import *
from security.jwt import *
from security.password import *
from sqlalchemy.orm import Session
from fastapi import HTTPException

def register_user(req: RegisterUser,db: Session):
    check= db.query(UserModel).filter(UserModel.email== req.email).first()
    if check :
        raise HTTPException(
            status_code= 409,
            detail='email bi trung'
        )

    hash_password= hash_pass(req.password)
    user = UserModel(
        email=req.email,
        password_hash= hash_password
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(req:LoginUser,db: Session):
    check= db.query(UserModel).filter(UserModel.email== req.email).first()
    if check is None :
        raise HTTPException(
            status_code= 404,
            detail='Khong tim thay ng dung'
        )

    check_pass= verify_pass(req.password,check.password_hash)

    if not check_pass:
        raise HTTPException(
            status_code=401,
            detail='email hoac mk sai'
        )

    access_token=create_access_token(check.email,check.id)
    return {
        'access_token': access_token,
        'token_type':'bearer'
    }
