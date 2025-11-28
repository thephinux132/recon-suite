from fastapi import APIRouter, Depends, Query
from app.services.shodan_service import shodan_service
from app.schemas.shodan import ShodanSearchResponse, ShodanSearchQuery

router = APIRouter()

@router.get("/search", response_model=ShodanSearchResponse)
def search_shodan(
    query: str = Query(
        ...,
        min_length=1,
        description="The Shodan search query string. Examples: 'apache country:US', 'port:22', 'nginx version:1.10.3'",
    )
):
    """
    Performs a search on Shodan for devices and services matching the given query.
    
    This endpoint utilizes the Shodan API to retrieve information about devices
    connected to the Internet. It requires a configured SHODAN_API_KEY.
    """
    # The shodan_service.search_host method returns the raw Shodan response
    # which includes 'matches' and 'total'. We directly use that here.
    shodan_results = shodan_service.search_host(query)
    
    # We need to transform the raw Shodan results into our defined schema (ShodanHostData)
    # Shodan's API returns a lot of fields, we'll pick the most relevant ones.
    
    # This transformation logic ensures that the frontend receives data in a consistent format
    # and only the data it needs, simplifying frontend development and reducing payload size.
    
    formatted_matches = []
    for match in shodan_results.get('matches', []):
        formatted_matches.append({
            "ip_str": match.get('ip_str'),
            "port": match.get('port'),
            "hostnames": match.get('hostnames', []),
            "org": match.get('org'),
            "os": match.get('os'),
            "data": match.get('data'),
            "timestamp": match.get('timestamp'),
            "_shodan_raw": match # Store raw match for future extensibility if needed
        })

    return ShodanSearchResponse(total=shodan_results.get('total', 0), matches=formatted_matches)
