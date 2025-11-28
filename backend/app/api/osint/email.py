from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import EmailStr

from app.schemas.email import Breach
from app.services import hibp_service

router = APIRouter()

@router.get(
    "/breaches/{email}",
    response_model=list[Breach],
    summary="Check an email address for breaches",
    description="""
    Looks up an email address in the Have I Been Pwned (HIBP) database.
    
    - **Requires HIBP_API_KEY to be configured on the server.**
    - Returns a list of breach details if found.
    - Returns an empty list if the email is not found in any breaches.
    """
)
def check_email_for_breaches(email: EmailStr):
    """
    Endpoint to check a single email address for public breaches.
    """
    try:
        breaches = hibp_service.get_breaches_for_email(email=email)
        return breaches
    except hibp_service.HIBPServiceError as e:
        # The service layer raises specific, safe-to-expose errors.
        # We convert them into standard HTTP exceptions for the client.
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception:
        # Catch any other unexpected errors and return a generic server error
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred on the server."
        )
