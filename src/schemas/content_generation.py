from pydantic import BaseModel, Field


class ContentGenerationOutput(BaseModel):
    content_title: str = Field(..., min_length=10)
    content_hook: str = Field(..., min_length=10)
    content_format: str = Field(..., min_length=3)
    content_angle: str = Field(..., min_length=10)
    content_cta: str = Field(..., min_length=10)