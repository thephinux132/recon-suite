from pydantic import BaseModel, Field
from typing import List

class SubdomainRequest(BaseModel):
    """
    Request model for initiating a subdomain enumeration scan.
    """
    domain: str = Field(..., min_length=1, description="The target domain to scan for subdomains.")

class Subdomain(BaseModel):
    """
    Represents a single discovered subdomain.
    """
    name: str

class SubdomainResponse(BaseModel):
    """
    Response model containing the list of discovered subdomains.
    """
    subdomains: List[Subdomain]
