import httpx
from fastapi import HTTPException
import logging

from app.core.config import get_settings, get_system_prompt

# Initialize logger for this module
logger = logging.getLogger(__name__)

# Fetch settings once
settings = get_settings()

OLLAMA_API_URL = f"{settings.OLLAMA_API_BASE_URL}/api/generate"

async def generate_text_from_ollama(prompt: str) -> str:
    """
    Sends a prompt to the Ollama API and returns the generated text.
    """
    logger.info(f"Sending prompt to Ollama model: {settings.OLLAMA_MODEL_NAME}")

    # --- Security: Prepend the system prompt ---
    # This combines the pre-configured system prompt (read from a file)
    # with the user's prompt.
    system_prompt = get_system_prompt()
    final_prompt = f"{system_prompt}\n\nUser Request: {prompt}"

    payload = {
        "model": settings.OLLAMA_MODEL_NAME,
        "prompt": final_prompt,
        "stream": False
    }

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(OLLAMA_API_URL, json=payload)

            # --- Security: Defend against server-side errors ---
            response.raise_for_status()

            response_data = response.json()
            
            # --- Security: Validate response format ---
            if "response" not in response_data:
                logger.error("Ollama API response did not contain 'response' key.")
                raise HTTPException(status_code=500, detail="Invalid response format from LLM service.")

            logger.info("Successfully received response from Ollama.")
            return response_data["response"]

    except httpx.RequestError as e:
        # Handles network-related errors like connection refused.
        logger.error(f"Could not connect to Ollama service at {OLLAMA_API_URL}: {e}")
        raise HTTPException(
            status_code=503,  # Service Unavailable
            detail="The LLM service is currently unavailable."
        )
    except httpx.HTTPStatusError as e:
        # Handles non-2xx responses from the API.
        logger.error(f"Ollama API returned an error: {e.response.status_code} - {e.response.text}")
        raise HTTPException(
            status_code=502,  # Bad Gateway
            detail="Received an invalid response from the upstream LLM service."
        )
