from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

# Define a minimal set of fields to extract from Shodan host data
# The actual Shodan host object contains many more fields, but we'll focus on these
# for a cleaner API response and frontend display.
# Full list of fields: https://developer.shodan.io/api/host-filters

class ShodanHostData(BaseModel):
    ip_str: str = Field(..., description="IP address of the host.")
    port: int = Field(..., description="Port number of the service.")
    hostnames: List[str] = Field(default_factory=list, description="List of hostnames associated with the IP.")
    org: Optional[str] = Field(None, description="Organization that owns the IP.")
    os: Optional[str] = Field(None, description="Operating system of the host.")
    data: str = Field(..., description="Raw banner of the service.")
    timestamp: Optional[str] = Field(None, description="When the banner was last updated.")
    
    # Adding a generic field to catch any other important but non-standardized fields
    # Shodan's API can be quite dynamic, so this helps with flexibility.
    shodan_raw: Dict[str, Any] = Field(default_factory=dict, description="Raw Shodan data for this service, if needed.")

class ShodanSearchResponse(BaseModel):
    total: int = Field(..., description="Total number of results found.")
    matches: List[ShodanHostData] = Field(..., description="List of matching host data.")
    
    # Optional: If we want to return facets, we can add a field for them.
    # facets: Optional[Dict[str, List[Dict[str, Any]]]] = Field(None, description="Facets data from the search.")

class ShodanSearchQuery(BaseModel):
    query: str = Field(..., min_length=1, description="The Shodan search query string.")
