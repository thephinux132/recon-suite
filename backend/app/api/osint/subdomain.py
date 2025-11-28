from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool

# Import schemas and service
from app.schemas.subdomain import SubdomainRequest, SubdomainResponse
from app.services import subdomain_service

router = APIRouter()

@router.post("/enumerate", response_model=SubdomainResponse)
async def enumerate_subdomains_endpoint(request: SubdomainRequest):
    """
    Accepts a domain and returns a list of its discovered subdomains.
    """
    print(f"API: Received request to enumerate subdomains for: {request.domain}")
    try:
        # The subscraper library can be slow as it scrapes many sources.
        # Run it in a thread pool to avoid blocking the server's event loop.
        subdomains_list = await run_in_threadpool(subdomain_service.enumerate_subdomains, request.domain)
        
        return SubdomainResponse(subdomains=subdomains_list)

    except subdomain_service.SubdomainEnumerationError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        print(f"An unexpected error occurred in subdomain enumeration endpoint: {e}")
        raise HTTPException(status_code=500, detail="An internal server error occurred.")
