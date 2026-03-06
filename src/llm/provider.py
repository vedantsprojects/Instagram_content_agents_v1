from litellm import completion
from src.config import get_model_name


def call_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Minimal LiteLLM wrapper for text generation.
    """
    response = completion(
        model=get_model_name(),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
    )

    return response["choices"][0]["message"]["content"]