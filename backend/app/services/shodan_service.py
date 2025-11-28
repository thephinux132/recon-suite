import shodan
from fastapi import HTTPException
from app.core.config import get_settings
import logging

# Initialize logger
logger = logging.getLogger(__name__)

# Retrieve settings
settings = get_settings()

class ShodanService:
    def __init__(self):
        self.api_key = settings.SHODAN_API_KEY
        if not self.api_key:
            logger.warning("SHODAN_API_KEY is not set. Shodan functionality will be disabled.")
            self.api = None
        else:
            self.api = shodan.Shodan(self.api_key)

    def search_host(self, query: str):
        if not self.api:
            raise HTTPException(status_code=503, detail="Shodan API key is not configured.")

        try:
            # Perform the search
            # The 'query' parameter is the actual search query for Shodan.
            # Shodan's documentation: https://developer.shodan.io/api/examples
            # Limit the fields returned to reduce data transfer and simplify processing
            # Available fields: https://developer.shodan.io/api/host-filters
            # Example fields: ip_str, port, hostnames, org, os, data (raw banner)
            results = self.api.search(query, facets=[
                ('country', 5),
                ('org', 5),
                ('port', 5)
            ])
            
            # Shodan returns a dictionary with 'matches' and 'total'.
            # We are interested in the 'matches' list.
            return results

        except shodan.exception.APIError as e:
            # Handle specific Shodan API errors
            logger.error(f"Shodan API error for query '{query}': {e}")
            if "No information available for that query." in str(e):
                 raise HTTPException(status_code=404, detail="No results found for the given query.")
            elif "Invalid API key" in str(e):
                raise HTTPException(status_code=401, detail="Invalid Shodan API key.")
            elif "Search query is too broad" in str(e):
                raise HTTPException(status_code=400, detail="Shodan search query is too broad. Please be more specific.")
            elif "rate limit" in str(e).lower():
                raise HTTPException(status_code=429, detail="Shodan API rate limit exceeded. Please try again later.")
            elif "Access denied" in str(e) or "403" in str(e):
                raise HTTPException(status_code=403, detail="Shodan API error: Access denied. Please verify your API key is correct and has the required permissions.")
            else:
                raise HTTPException(status_code=500, detail=f"A Shodan API error occurred: {e}")
        except Exception as e:
            # Catch any other unexpected errors
            logger.error(f"Unexpected error during Shodan search for query '{query}': {e}")
            raise HTTPException(status_code=500, detail=f"An unexpected error occurred during Shodan search: {e}")

shodan_service = ShodanService()
