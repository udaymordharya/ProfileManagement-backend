from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import engine
from . import models, schemas, crud, auth
from .deps import get_db, get_current_user

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/auth/signup", response_model=schemas.UserOut)
def signup(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, user_in.email):
        raise HTTPException(status_code=400, detail="Email exists")
    return crud.create_user(db, user_in.email, user_in.password, user_in.name)

@app.post("/auth/login")
def login(login_in: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, login_in.email)
    if not user or not auth.verify_password(login_in.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = auth.create_access_token(str(user.id))
    return {"access_token": token, "token_type": "bearer"}

@app.get("/profile/me", response_model=schemas.UserOut)
def get_profile(current_user = Depends(get_current_user)):
    return current_user

@app.put("/profile/me", response_model=schemas.UserOut)
def update_profile(update: schemas.UserUpdate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.update_user_profile(db, current_user, update.name, update.bio)
