# Role based Access Control (RBAC) with FastAPI and JWT(Admin Route)

from fastapi import APIRouter, Depends, HTTPException
from authRoute_utils import get_current_user
from database import get_db
from sqlalchemy.orm import Session
from model import Users

router = APIRouter()

@router.get("/admin/list")
def read_admin(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    print(current_user)
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not an Admin user")
    
    return {"message": "Welcome, Admin!"}


@router.put("/admin/promote/{user_id}")
def promote_user_to_admin(user_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not an Admin user")

    db_user = db.query(Users).filter(Users.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    new_role = input("Enter new role for the user (e.g., 'admin', 'user'): ")
    db_user.role = new_role  #type: ignore
    db.commit()
    db.refresh(db_user)

    return {"message": "User promoted to admin", "user": {"id": db_user.id, "username": db_user.email}}