import whois
from fastapi import HTTPException

def get_whois_data(domain: str):
    """
    Performs a WHOIS lookup for the given domain using the python-whois library.

    Args:
        domain: The domain name to look up.

    Returns:
        A dictionary-like object containing the parsed WHOIS data.

    Raises:
        HTTPException: 
            - 404 if the domain is not found or the WHOIS query fails in a predictable way.
            - 500 for unexpected errors (e.g., network issues).
    """
    try:
        # The python-whois library can sometimes be slow, as it's performing a live network request.
        whois_info = whois.whois(domain)
        
        # The library returns an object with `domain_name` attribute being None if it fails to parse.
        # This is a check to ensure we got a valid response.
        if not whois_info.domain_name:
            raise HTTPException(
                status_code=404,
                detail=f"WHOIS data could not be found or parsed for the domain: {domain}. The domain might not exist or may not have public WHOIS records."
            )
            
        return whois_info
        
    except Exception as e:
        # Convert the exception to its string representation to inspect its content.
        error_message = str(e)
        
        # The python-whois library, when a domain is not found, often raises a generic
        # exception with a message like "No match for...". We can check for this text
        # to provide a more specific and accurate HTTP 404 error.
        if "No match for" in error_message:
            raise HTTPException(
                status_code=404, 
                detail=f"The domain '{domain}' was not found or has no public WHOIS record."
            )
        
        # For any other unexpected exceptions (e.g., network timeouts, parsing errors
        # not caught above), we return a generic 500 error to avoid leaking implementation details.
        raise HTTPException(
            status_code=500, 
            detail=f"An unexpected server error occurred during the WHOIS lookup."
        )
