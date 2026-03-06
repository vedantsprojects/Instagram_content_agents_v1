from pydantic import BaseModel, Field
from typing import List


class SEOContentOutput(BaseModel):
    post_caption: str = Field(..., min_length=30)
    post_hashtags: List[str] = Field(..., min_length=3)
    post_script: List[str] = Field(..., min_length=3)