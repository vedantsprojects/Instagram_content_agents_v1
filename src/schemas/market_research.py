from pydantic import BaseModel, Field
from typing import List


class MarketResearchOutput(BaseModel):
    trend_report: str = Field(..., min_length=20)
    strategy_brief: str = Field(..., min_length=20)
    trend_keywords: List[str] = Field(..., min_length=1)
    content_pillars: List[str] = Field(..., min_length=1)
    recommended_formats: List[str] = Field(..., min_length=1)