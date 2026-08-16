from datetime import datetime,timezone,timedelta
from jose import jwt,JWTError

SECRET_KEY='ahsd920-ee2'
ALGORITHIM='HS256'
ACCESS_TOKEN_TIME=30


def create_access_token(email: str, user_id: int):
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_TIME)
    pay_load={
        'sub': email,
        'user_id': user_id,
        'exp': expire
    }
    token = jwt.encode(pay_load,SECRET_KEY,algorithm=ALGORITHIM)
    return token


def decode_access_token(token:str):
    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHIM]
        )
        return payload
    except JWTError:
        return None

