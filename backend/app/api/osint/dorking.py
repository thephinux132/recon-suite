from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
import json

# Import the decoupled Pydantic models from the new schemas file
from app.schemas.dorking import (
    DorkingQuery,
    DorkingResponse,
    DorkingGenerateRequest,
    DorkingGenerateResponse,
    DorkingAnalysisResponse,
)

# Import services
from app.services import dorking_service, ollama_service

# Create a new router for dorking endpoints
router = APIRouter()

# --- API Endpoints ---

@router.post("/search", response_model=DorkingResponse)
async def execute_dorking_query(query: DorkingQuery):
    """
    Executes a dorking query by calling the dorking service.
    """
    print(f"API: Received dorking query: {query.query}")
    
    try:
        # Run the synchronous scraping function in a thread pool to avoid blocking
        results_data = await run_in_threadpool(dorking_service.run_dorking_query, query.query)
        return DorkingResponse(results=results_data)
    except dorking_service.DorkingError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise HTTPException(status_code=500, detail="An internal server error occurred.")

@router.post("/generate-queries", response_model=DorkingGenerateResponse)
async def generate_dorking_queries(request: DorkingGenerateRequest):
    """
    Uses the LLM to generate dorking queries for a given domain.
    """
    print(f"API: Received request to generate dorks for domain: {request.domain}")
    
    # Construct the prompt for the LLM.
    # This phrasing emphasizes the ethical and defensive context more strongly.
    prompt = (
        f"For the domain '{request.domain}', please generate 5 advanced **Google Dorks**. "
        "A Google Dork is a web search query that uses advanced Google search operators "
        "(e.g., `site:`, `intitle:`, `inurl:`, `filetype:`) to find specific information. "
        "For example, `site:example.com intitle:admin` is a Google Dork, not a command-line tool. "
        "Focus on publicly available information to identify potential security "
        "misconfigurations, data exposures, or insecure development practices. "
        "Prioritize dorks that help improve defensive posture and aid in vulnerability research. "
        "Provide only the Google Dork query itself, followed by a brief explanation of its purpose."
    )

    try:
        # Call the ollama service
        generated_text = await ollama_service.generate_text_from_ollama(prompt)
        return DorkingGenerateResponse(dorks=generated_text)
    except HTTPException as e:
        # Re-raise exceptions from the service layer
        raise e
    except Exception as e:
        print(f"An unexpected error occurred while generating dorks: {e}")
        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred while generating dorks."
        )

@router.post("/analyze", response_model=DorkingAnalysisResponse)
async def analyze_dorking_results(query: DorkingQuery):
    """
    Executes a dork query, then sends the results to the LLM for analysis.
    """
    print(f"API: Received request to analyze dork: {query.query}")

    try:
        # Step 1: Execute the dorking query to get results in a non-blocking way
        search_results = await run_in_threadpool(dorking_service.run_dorking_query, query.query)
        if not search_results:
            return DorkingAnalysisResponse(analysis="The dorking query returned no results to analyze.")

        # Step 2: Format the results for the LLM prompt
        # The service now returns Pydantic models, so .dict() will work.
        results_str = json.dumps([r.dict() for r in search_results], indent=2)
        
        # Step 3: Construct a specialized prompt for analysis
        analysis_prompt = (
            "As a cybersecurity analyst, review the following Google Dorking search results. "
            f"The original query was: `{query.query}`\n\n"
            "Here are the top results in JSON format:\n"
            f"```json\n{results_str}\n```\n\n"
            "Based *only* on the provided titles, links, and snippets, please provide a brief, actionable summary. "
            "Your summary should:\n"
            "1. State the primary finding or potential exposure in one sentence.\n"
            "2. List the top 1-3 most interesting or concerning URLs and briefly explain why.\n"
            "3. Conclude with a recommended next step for a security analyst."
        )

        # Step 4: Call the Ollama service with the new prompt
        analysis_text = await ollama_service.generate_text_from_ollama(analysis_prompt)
        return DorkingAnalysisResponse(analysis=analysis_text)

    except dorking_service.DorkingError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except HTTPException as e:
        # Re-raise exceptions from the service layer (e.g., Ollama is down)
        raise e
    except Exception as e:
        print(f"An unexpected error occurred during analysis: {e}")
        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred during analysis."
        )
