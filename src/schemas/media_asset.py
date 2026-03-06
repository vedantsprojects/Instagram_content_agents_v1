from typing import List
from pydantic import BaseModel, Field


class SelectedAssetPrompt(BaseModel):
    item_number: int
    headline: str = Field(..., min_length=3)
    image_prompt: str = Field(..., min_length=10)


class MediaAssetOutput(BaseModel):
    thumbnail_prompt: str = Field(..., min_length=10)
    selected_asset_prompts: List[SelectedAssetPrompt] = Field(..., min_length=1)