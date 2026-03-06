from typing import Optional, TypedDict, List, Dict, Any


class AgentState(TypedDict):
    # user/business inputs
    business_goal: str
    niche: str
    target_platform: str
    target_audience: str

    # market research outputs
    trend_report: Optional[str]
    strategy_brief: Optional[str]
    trend_keywords: Optional[List[str]]
    content_pillars: Optional[List[str]]
    recommended_formats: Optional[List[str]]

    # validation gate outputs
    research_is_valid: Optional[bool]
    research_feedback: Optional[str]

    # content generation outputs
    content_title: Optional[str]
    content_hook: Optional[str]
    content_format: Optional[str]
    content_angle: Optional[str]
    content_cta: Optional[str]

    # publishable content outputs
    post_caption: Optional[str]
    post_hashtags: Optional[List[str]]
    post_script: Optional[List[str]]

    # creative brief outputs
    creative_theme: Optional[str]
    visual_style: Optional[str]
    asset_plan: Optional[List[Dict[str, Any]]]

    # media asset outputs
    thumbnail_prompt: Optional[str]
    selected_asset_prompts: Optional[List[Dict[str, Any]]]

    # rendered asset outputs
    render_run_dir: Optional[str]
    cover_image_path: Optional[str]
    rendered_asset_paths: Optional[List[str]]

    # system/meta
    status: str
    error: Optional[str]