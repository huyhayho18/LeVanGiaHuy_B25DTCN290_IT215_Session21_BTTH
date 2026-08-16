from sqlalchemy.orm import Session

from models.user import *

def get_user(user_id:int,email:str,db:Session):
    user = (
        db.query(UserModel)
        .filter(
            UserModel.id == user_id,
            UserModel.email == email
        )
        .first()
    )

    return user