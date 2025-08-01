"""
Authentication middleware for Firebase Auth integration
"""

from fastapi import HTTPException, Depends, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
import logging
from firebase_config import FirebaseAuth

logger = logging.getLogger(__name__)

# HTTP Bearer token scheme
security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """
    Get current authenticated user from Firebase token
    
    Args:
        credentials: HTTP Bearer credentials
        
    Returns:
        User info dictionary
        
    Raises:
        HTTPException: If authentication fails
    """
    try:
        token = credentials.credentials
        user_info = FirebaseAuth.verify_token(token)
        
        if not user_info:
            raise HTTPException(
                status_code=401,
                detail="Invalid authentication token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return user_info
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Authentication error: {str(e)}")
        raise HTTPException(
            status_code=401,
            detail="Authentication failed",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_optional_user(
    authorization: Optional[str] = Header(None)
) -> Optional[dict]:
    """
    Get current user if authenticated, otherwise return None
    
    Args:
        authorization: Authorization header
        
    Returns:
        User info dictionary or None
    """
    if not authorization or not authorization.startswith("Bearer "):
        return None
    
    try:
        token = authorization[7:]  # Remove "Bearer " prefix
        user_info = FirebaseAuth.verify_token(token)
        return user_info
    except Exception as e:
        logger.warning(f"Optional authentication failed: {str(e)}")
        return None

# Dependency for required authentication
def require_auth():
    """Dependency that requires authentication"""
    return get_current_user

# Dependency for optional authentication
def optional_auth():
    """Dependency that allows optional authentication"""
    return get_optional_user 