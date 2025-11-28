import functools
import pathlib
from pydantic_settings import BaseSettings, SettingsConfigDict

# Get the root directory of the backend application
# This makes file paths relative to the project root, which is more robust.
BACKEND_ROOT = pathlib.Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    """
    Manages application-wide settings.
    """
    OLLAMA_API_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL_NAME: str
    
    # Path to the system prompt file, relative to the backend root.
    OLLAMA_SYSTEM_PROMPT_PATH: str = "app/core/system_prompt.txt"

    # API key for the "Have I Been Pwned" service.
    # For educational use, can be left unset, but the email recon tool will be disabled.
    HIBP_API_KEY: str | None = None

    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding='utf-8')

@functools.lru_cache
def get_settings() -> Settings:
    return Settings()

@functools.lru_cache
def get_system_prompt() -> str:
    """
    Reads the system prompt from the file specified in settings.

    The result is cached using lru_cache for efficiency, so the file is only
    read from disk once.
    """
    settings = get_settings()
    prompt_path = BACKEND_ROOT / settings.OLLAMA_SYSTEM_PROMPT_PATH
    try:
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        # Provide a fallback or raise a more specific error if the file is critical
        return "You are a helpful assistant."
