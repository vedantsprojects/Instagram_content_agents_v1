from pydantic import BaseModel, Field


class ResearchValidationOutput(BaseModel):
    research_is_valid: bool
    research_feedback: str = Field(..., min_length=10)