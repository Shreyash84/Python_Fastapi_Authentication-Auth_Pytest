"""from fastapi import APIRouter, Depends, HTTPException
from authRoute_utils import get_current_user

router = APIRouter()

@router.get("/protected")
def read_protected(current_user: dict = Depends(get_current_user)):
    return {"message": f"Hello {current_user['sub']}!", "role": current_user["role"]}"""
