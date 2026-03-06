import os
from dotenv import load_dotenv

load_dotenv()


def get_model_name() -> str:
    """
    Returns the model name to use with LiteLLM.
    Example values:
    - openai/gpt-4o-mini
    - gemini/gemini-2.0-flash
    - groq/llama-3.3-70b-versatile
    """
    return os.getenv("MODEL_NAME", "openai/gpt-4o-mini")


def validate_env() -> None:
    """
    Minimal environment validation.
    We allow multiple providers, so we only check that at least one key exists.
    """
    possible_keys = [
        os.getenv("OPENAI_API_KEY"),
        os.getenv("GEMINI_API_KEY"),
        os.getenv("GROQ_API_KEY"),
    ]

    if not any(possible_keys):
        raise EnvironmentError(
            "No API key found. Set OPENAI_API_KEY or GEMINI_API_KEY or GROQ_API_KEY in .env"
        )