from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import get_db
from security.jwt import decode_access_token
from service.user_service import get_user
from Schemas.auth import UserRespone

router = APIRouter(prefix='/users', tags=['Users'])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')


@router.get('/me', response_model=UserRespone)
def get_me(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail='Token khong hop le hoac da het han'
        )

    email = payload.get('sub')
    user_id = payload.get('user_id')

    user = get_user(user_id, email, db)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail='Khong tim thay nguoi dung'
        )

    return user
