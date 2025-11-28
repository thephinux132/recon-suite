from fastapi import APIRouter, Depends, HTTPException, Path
from app.services import whois_service
import re

router = APIRouter()

# A simple regex to provide a basic sanity check for domain names.
# This helps prevent obviously invalid inputs from even reaching the service.
# It is NOT a comprehensive validation, but a first line of defense.
DOMAIN_REGEX = re.compile(
    r"^(?:[a-zA-Z0-9]"  # First character
    r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)"  # Subdomains
    r"+[a-zA-Z]{2,6}$"  # TLD
)

@router.get("/{domain}")
def get_whois_lookup(
    domain: str = Path(
        ...,
        title="Domain Name",
        description="The domain to perform a WHOIS lookup on (e.g., 'google.com').",
        min_length=3,
        max_length=255,
    )
):
    """
    Performs a WHOIS lookup for the given domain name.
    
    The backend uses the `python-whois` library to query public WHOIS records directly.
    The structure and availability of the returned data can vary significantly between
    different domains and registrars.
    """
    if not DOMAIN_REGEX.match(domain):
        raise HTTPException(
            status_code=400,
            detail="Invalid domain name format provided. Please enter a valid domain (e.g., 'example.com')."
        )
    
    # Delegate the core logic to the service layer.
    # This keeps the API endpoint clean and focused on request/response handling.
    return whois_service.get_whois_data(domain)
