from fastapi import APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from authRoute_utils import create_access_token, create_refresh_token, decode_token
from userSchema import Token, UserCreate, UserResponse
from database import get_db
from model import Users
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, status
from passlib.context import CryptContext

router = APIRouter(
    prefix="/auth",
   tags=["auth"]
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    # Hash the password
    hashed_password = pwd_context.hash(user.password)
    db_user = Users(email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = db.query(Users).filter(Users.email == form_data.username).first()
    if not db_user or not pwd_context.verify(form_data.password, db_user.password):   #type: ignore
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    access = create_access_token({"sub": db_user.email, "role": db_user.role})
    refresh = create_refresh_token({"sub": db_user.email, "role": db_user.role})
    print("Access:", access, "\nRefresh:", refresh)
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}   

# Refresh token to get new access token
@router.post("/refresh", response_model=Token)
def refresh_token(refresh_token: str):
    payload = decode_token(refresh_token)
 #  print(payload)
    username = payload.get("sub")
    role = payload.get("role")
    new_access = create_access_token({"sub": username, "role": role})
    return {"access_token": new_access, "refresh_token": refresh_token, "token_type": "bearer"}