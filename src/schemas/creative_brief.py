from typing import List
from pydantic import BaseModel, Field


class AssetBlock(BaseModel):
    item_number: int
    headline: str = Field(..., min_length=3)
    body: str = Field(..., min_length=3)
    visual_idea: str = Field(..., min_length=5)
    image_prompt: str = Field(..., min_length=10)


class CreativeBriefOutput(BaseModel):
    creative_theme: str = Field(..., min_length=5)
    visual_style: str = Field(..., min_length=5)
    asset_plan: List[AssetBlock] = Field(..., min_length=3)