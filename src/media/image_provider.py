import base64
from pathlib import Path
from google import genai
import os


client = genai.Client()


def generate_image(prompt: str, output_path: str):
    """
    Generate image using Gemini image model and save locally
    """

    model = os.getenv("IMAGE_MODEL", "gemini-3.1-flash-image-preview")

    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )

    for part in response.candidates[0].content.parts:
        if hasattr(part, "inline_data") and part.inline_data:
            image_data = base64.b64decode(part.inline_data.data)

            path = Path(output_path)
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(path, "wb") as f:
                f.write(image_data)

            return str(path)

    raise RuntimeError("No image returned from model")