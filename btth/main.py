from fastapi import FastAPI
from database import engine, Base
from routers import auth, user

Base.metadata.create_all(bind=engine)

app = FastAPI(title='JWT Authentication API')

app.include_router(auth.router)
app.include_router(user.router)
