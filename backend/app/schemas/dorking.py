from pydantic import BaseModel, Field

# --- Pydantic Models for Dorking Data Structures ---

class DorkingQuery(BaseModel):
    """
    Represents the input from the user for a dorking query.
    """
    query: str = Field(..., min_length=1, description="The dorking query to execute.")

class DorkingResult(BaseModel):
    """
    Represents a single search result item.
    """
    title: str
    link: str
    snippet: str

class DorkingResponse(BaseModel):
    """
    Represents the full response sent back to the client for a standard search.
    """
    results: list[DorkingResult]

class DorkingGenerateRequest(BaseModel):
    """
    Represents the input for generating dorking queries.
    """
    domain: str = Field(..., min_length=1, description="The target domain for which to generate dorks.")

class DorkingGenerateResponse(BaseModel):
    """
    Represents the LLM-generated dorks.
    """
    dorks: str

class DorkingAnalysisResponse(BaseModel):
    """
    Represents the LLM-generated analysis of dorking results.
    """
    analysis: str
