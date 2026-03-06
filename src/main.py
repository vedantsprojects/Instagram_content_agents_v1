from langgraph.graph import StateGraph, START, END

from src.state import AgentState
from src.agents.market_research import market_research_node
from src.agents.research_validator import research_validator_node
from src.agents.content_creator import content_creator_node
from src.agents.seo_content_producer import seo_content_producer_node
from src.agents.creative_brief_generator import creative_brief_generator_node
from src.agents.media_asset_generator import media_asset_generator_node
from src.agents.image_asset_renderer import image_asset_renderer_node
from src.config import validate_env


def build_graph():
    graph_builder = StateGraph(AgentState)

    graph_builder.add_node("market_research", market_research_node)
    graph_builder.add_node("research_validator", research_validator_node)
    graph_builder.add_node("content_creator", content_creator_node)
    graph_builder.add_node("seo_content_producer", seo_content_producer_node)
    graph_builder.add_node("creative_brief_generator", creative_brief_generator_node)
    graph_builder.add_node("media_asset_generator", media_asset_generator_node)
    graph_builder.add_node("image_asset_renderer", image_asset_renderer_node)

    graph_builder.add_edge(START, "market_research")
    graph_builder.add_edge("market_research", "research_validator")
    graph_builder.add_edge("research_validator", "content_creator")
    graph_builder.add_edge("content_creator", "seo_content_producer")
    graph_builder.add_edge("seo_content_producer", "creative_brief_generator")
    graph_builder.add_edge("creative_brief_generator", "media_asset_generator")
    graph_builder.add_edge("media_asset_generator", "image_asset_renderer")
    graph_builder.add_edge("image_asset_renderer", END)

    return graph_builder.compile()


def main():
    validate_env()

    graph = build_graph()

    initial_state: AgentState = {
        "business_goal": "Grow an AI influencer business that eventually becomes a self-sufficient content and lead generation system",
        "niche": "AI agents for business automation",
        "target_platform": "Instagram",
        "target_audience": "founders, creators, agencies, and SMB owners interested in automation and AI productivity",
        "trend_report": None,
        "strategy_brief": None,
        "trend_keywords": [],
        "content_pillars": [],
        "recommended_formats": [],
        "research_is_valid": None,
        "research_feedback": None,
        "content_title": None,
        "content_hook": None,
        "content_format": None,
        "content_angle": None,
        "content_cta": None,
        "post_caption": None,
        "post_hashtags": None,
        "post_script": None,
        "creative_theme": None,
        "visual_style": None,
        "asset_plan": None,
        "thumbnail_prompt": None,
        "selected_asset_prompts": None,
        "render_run_dir": None,
        "cover_image_path": None,
        "rendered_asset_paths": None,
        "status": "initialized",
        "error": None,
    }

    result = graph.invoke(initial_state)

    print("\nSTATUS:\n", result["status"])
    print("\nCONTENT TITLE:\n", result["content_title"])
    print("\nCONTENT FORMAT:\n", result["content_format"])
    print("\nTHUMBNAIL PROMPT:\n", result["thumbnail_prompt"])
    print("\nSELECTED ASSET PROMPTS:\n", result["selected_asset_prompts"])
    print("\nRENDER RUN DIR:\n", result["render_run_dir"])
    print("\nCOVER IMAGE PATH:\n", result["cover_image_path"])
    print("\nRENDERED ASSET PATHS:\n", result["rendered_asset_paths"])
    print("\nERROR:\n", result["error"])
    print("\nRESEARCH IS VALID:\n", result["research_is_valid"])
    print("\nCONTENT TITLE:\n", result["content_title"])
    print("\nPOST CAPTION:\n", result["post_caption"])
    print("\nCREATIVE THEME:\n", result["creative_theme"])
    print("\nTHUMBNAIL PROMPT:\n", result["thumbnail_prompt"])

    if result["error"]:
        print("\nERROR:\n", result["error"])
        print("\nSTATUS:\n", result["status"])
        


if __name__ == "__main__":
    main()