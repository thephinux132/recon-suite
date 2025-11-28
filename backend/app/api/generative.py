from fastapi import APIRouter, Body, Depends, HTTPException
from app.services import ollama_service
from app.schemas.generative import GenerateTextRequest, GenerateTextResponse

# Create an APIRouter instance for this module.
# This helps in organizing endpoints and can be included in the main app.
router = APIRouter()

@router.post(
    "/generate/text",
    response_model=GenerateTextResponse,
    summary="Generate text using the local LLM",
    description="Receives a prompt and uses the configured Ollama model to generate a textual response.",
    tags=["Generative AI"] # Tag for OpenAPI documentation
)
async def generate_text(
    request: GenerateTextRequest = Body(...)
):
    """
    Handles the API request to generate text.

    - It receives a JSON request containing the prompt.
    - It uses the `ollama_service` to process the prompt.
    - It returns the generated text in a structured JSON response.

    Security:
    - FastAPI automatically validates the incoming request against the
      `GenerateTextRequest` schema, including the max_length constraint,
      which helps prevent prompt-based DoS or abuse.
    - The `ollama_service` contains its own error handling, which is
      propagated here as appropriate HTTP exceptions.
    """
    try:
        generated_text = await ollama_service.generate_text_from_ollama(prompt=request.prompt)
        return GenerateTextResponse(generated_text=generated_text)
    except HTTPException as e:
        # Re-raise HTTPExceptions from the service layer directly.
        # This maintains the separation of concerns, as the service layer
        # is responsible for knowing why the request failed.
        raise e
    except Exception as e:
        # Catch any other unexpected errors and return a generic 500 error.
        # This prevents leaking internal implementation details in error messages.
        return HTTPException(status_code=500, detail="An unexpected error occurred.")
