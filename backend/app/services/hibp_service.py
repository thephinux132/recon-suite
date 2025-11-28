import requests
from fastapi import status, HTTPException

from app.core.config import get_settings
from app.schemas.email import Breach

class HIBPServiceError(Exception):
    """Custom exception for HIBP service-related errors."""
    pass

def get_breaches_for_email(email: str) -> list[Breach]:
    """
    Queries the Have I Been Pwned (HIBP) API for breaches associated with an email address.

    Args:
        email: The email address to check.

    Returns:
        A list of Breach objects. Returns an empty list if no breaches are found.

    Raises:
        HIBPServiceError: If the service is not configured or if there's an API error.
    """
    settings = get_settings()
    api_key = settings.HIBP_API_KEY

    if not api_key:
        raise HIBPServiceError("The HIBP service is not configured. Please set the HIBP_API_KEY environment variable.")

    api_url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
    
    headers = {
        "hibp-api-key": api_key,
        "user-agent": "recon-suite-educational-app"
    }

    try:
        response = requests.get(api_url, headers=headers, timeout=10)

        if response.status_code == status.HTTP_200_OK:
            # Successfully found breaches
            breach_data = response.json()
            return [Breach(**b) for b in breach_data]

        if response.status_code == status.HTTP_404_NOT_FOUND:
            # No breaches found for this email, which is a valid success case
            return []

        # Handle other potential HTTP errors from HIBP
        if response.status_code == status.HTTP_401_UNAUTHORIZED:
            raise HIBPServiceError("HIBP API key is invalid or not authorized.")
        if response.status_code == status.HTTP_403_FORBIDDEN:
             raise HIBPServiceError("Request to HIBP API was forbidden. This may be due to a missing User-Agent.")
        if response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
            raise HIBPServiceError("Rate limit exceeded for HIBP API. Please wait and try again.")
        
        # For other 4xx/5xx errors
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        # Handle network-level errors
        raise HIBPServiceError(f"An error occurred while communicating with the HIBP API: {e}")

    return [] # Should not be reached, but provides a safe default
