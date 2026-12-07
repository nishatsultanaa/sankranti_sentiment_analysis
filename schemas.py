from typing import List
from pydantic import BaseModel, Field


# Sub-task (a) Schema
class StateBusinessRegion(BaseModel):
    state: str = Field(description="South Indian state name")
    key_business_regions: List[str] = Field(
        description="Major commercial, agricultural, and industrial hubs in the state"
    )
    economic_drivers: List[str] = Field(
        description="Primary sectors driving Sankranthi trade (e.g., textiles, agro-commodities, gold, real estate)"
    )


class RegionAnalysisOutput(BaseModel):
    reasoning_cot: str = Field(
        description="Step-by-step Chain-of-Thought reasoning identifying regional hubs and festive trade drivers"
    )
    regions: List[StateBusinessRegion]


# Sub-task (b) Schema
class SentimentSource(BaseModel):
    region_or_state: str = Field(description="Target state or business region")
    website_name: str = Field(description="Name of the financial, regional news, or agri-market portal")
    url: str = Field(description="Base URL or domain of the source")
    sentiment_focus: str = Field(
        description="Type of sentiment tracked (e.g., mandi prices, retail footfall, consumer spending)"
    )


class SourceIdentificationOutput(BaseModel):
    reasoning_cot: str = Field(
        description="Chain-of-Thought reasoning matching regions to credible regional business/agri data portals"
    )
    sources: List[SentimentSource]


# Sub-task (c) & (d) Final Consolidated JSON Schema
class StateSankranthiSentiment(BaseModel):
    state: str
    festival_local_name: str = Field(description="e.g., Makara Sankranti, Pongal, Makaravilakku")
    business_regions: List[str]
    cultural_sentiment: str = Field(description="Summary of cultural mood, travel, and traditions")
    business_sentiment: str = Field(description="Summary of retail, FMCG, gold, auto, and B2B sentiment")
    harvesting_sentiment: str = Field(description="Summary of rabi/kharif crop yields, mandi arrivals, and rural liquidity")
    recommended_tracking_portals: List[str]


class FinalConsolidatedReport(BaseModel):
    chain_of_thought_summary: str = Field(
        description="Consolidated analytical reasoning across cultural, business, and agricultural dimensions"
    )
    overall_south_india_outlook: str = Field(
        description="Macro-level sentiment score/outlook (Bullish, Neutral, Cautious) with justification"
    )
    state_wise_analysis: List[StateSankranthiSentiment]
