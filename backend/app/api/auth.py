from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.auth import (
    RegisterRequest, LoginRequest, TokenResponse,
    RefreshTokenRequest, ChangePasswordRequest
)
from app.models.user import UserModel, UserResponse
from app.auth.password import hash_password, verify_password
from app.auth.jwt_handler import create_access_token, create_refresh_token
from app.auth.dependencies import get_current_user, verify_refresh_token
from app.database.mongodb import get_database
from datetime import datetime, timedelta
from typing import Dict
from bson import ObjectId
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(request: RegisterRequest):
    """Register a new user"""
    
    db = get_database()
    
    # Check if user already exists
    existing_user = db.users.find_one({"email": request.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Hash password
    hashed_password = hash_password(request.password)
    
    # Create user
    user_data = {
        "name": request.name,
        "email": request.email,
        "password": hashed_password,
        "createdAt": datetime.utcnow()
    }
    
    result = db.users.insert_one(user_data)
    user_id = str(result.inserted_id)
    
    # Create tokens
    access_token = create_access_token(data={"sub": user_id})
    refresh_token = create_refresh_token(data={"sub": user_id})
    
    # Prepare user response
    user_response = {
        "_id": user_id,
        "name": request.name,
        "email": request.email,
        "createdAt": user_data["createdAt"]
    }
    
    logger.info(f"New user registered: {request.email}")
    
    return TokenResponse(
        accessToken=access_token,
        refreshToken=refresh_token,
        user=user_response
    )


@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    """Login user"""
    
    db = get_database()
    
    # Find user
    user = db.users.find_one({"email": request.email})
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Verify password
    if not verify_password(request.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    user_id = str(user["_id"])
    
    # Create tokens with extended expiry if remember me is checked
    if request.rememberMe:
        access_token = create_access_token(
            data={"sub": user_id},
            expires_delta=timedelta(days=7)
        )
    else:
        access_token = create_access_token(data={"sub": user_id})
    
    refresh_token = create_refresh_token(data={"sub": user_id})
    
    # Prepare user response
    user_response = {
        "_id": user_id,
        "name": user["name"],
        "email": user["email"],
        "createdAt": user["createdAt"]
    }
    
    logger.info(f"User logged in: {request.email}")
    
    return TokenResponse(
        accessToken=access_token,
        refreshToken=refresh_token,
        user=user_response
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(request: RefreshTokenRequest):
    """Refresh access token"""
    
    payload = await verify_refresh_token(request.refreshToken)
    user_id = payload.get("sub")
    
    db = get_database()
    user = db.users.find_one({"_id": ObjectId(user_id)})
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    # Create new tokens
    access_token = create_access_token(data={"sub": user_id})
    refresh_token = create_refresh_token(data={"sub": user_id})
    
    # Prepare user response
    user_response = {
        "_id": user_id,
        "name": user["name"],
        "email": user["email"],
        "createdAt": user["createdAt"]
    }
    
    return TokenResponse(
        accessToken=access_token,
        refreshToken=refresh_token,
        user=user_response
    )


@router.post("/logout")
async def logout(current_user: Dict = Depends(get_current_user)):
    """Logout user (client should remove tokens)"""
    
    logger.info(f"User logged out: {current_user['email']}")
    
    return {"message": "Successfully logged out"}


@router.put("/change-password")
async def change_password(
    request: ChangePasswordRequest,
    current_user: Dict = Depends(get_current_user)
):
    """Change user password"""
    
    db = get_database()
    
    # Get user with password
    user = db.users.find_one({"_id": ObjectId(current_user["_id"])})
    
    # Verify current password
    if not verify_password(request.currentPassword, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect"
        )
    
    # Hash new password
    new_hashed_password = hash_password(request.newPassword)
    
    # Update password
    db.users.update_one(
        {"_id": ObjectId(current_user["_id"])},
        {"$set": {"password": new_hashed_password}}
    )
    
    logger.info(f"Password changed for user: {current_user['email']}")
    
    return {"message": "Password changed successfully"}
