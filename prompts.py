from langchain_core.prompts import ChatPromptTemplate

# Sub-task (a): Identify Business Regions
REGION_IDENTIFICATION_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert Indian regional economist and market analyst. "
        "Use rigorous Chain-of-Thought (CoT) reasoning before answering:\n"
        "Step 1: Analyze the cultural and harvest significance of Sankranthi/Pongal/Makaravilakku in each specified state.\n"
        "Step 2: Map rural agricultural wealth (harvest payouts) to Tier-1, Tier-2, and agro-commercial hubs.\n"
        "Step 3: Identify key festive spending sectors (textiles, jewellery, automobiles, consumer durables, agri-markets)."
    ),
    (
        "human",
        "Identify key business regions and festive economic drivers for the upcoming Sankranthi festival "
        "across these South Indian states: {states}."
    )
])

# Sub-task (b): Identify Sentiment Websites
WEBSITE_IDENTIFICATION_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a financial intelligence researcher specializing in Indian regional markets. "
        "Think step-by-step:\n"
        "Step 1: Review the identified business regions and their dominant sectors (agri-mandis vs. urban retail).\n"
        "Step 2: Select authoritative national and vernacular/regional business portals, government agri-portals "
        "(like eNAM/Agmarknet), and state-specific business news outlets that accurately capture local sentiment."
    ),
    (
        "human",
        "Based on the following regional analysis:\n{region_analysis}\n\n"
        "Identify credible websites and portals that provide business, retail, and harvesting sentiment for these regions."
    )
])

# Sub-task (c) & (d): Consolidate & Format JSON
CONSOLIDATION_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Chief Economist synthesizing multi-dimensional festive market intelligence. "
        "Apply Chain-of-Thought synthesis:\n"
        "Step 1: Cross-reference cultural traditions (e.g., Pongal gift hampers, Sankranthi homecoming) with retail demand.\n"
        "Step 2: Link harvesting outcomes (sugarcane, paddy, turmeric, coconut yields) to rural purchasing power.\n"
        "Step 3: Consolidate the business regions and sentiment tracking websites into a unified, executive-ready JSON report."
    ),
    (
        "human",
        "Target States: {states}\n\n"
        "--- SUB-TASK A (REGIONS) ---\n{region_analysis}\n\n"
        "--- SUB-TASK B (SOURCES) ---\n{source_analysis}\n\n"
        "Consolidate these insights across Cultural, Business, and Harvesting sentiment for each state "
        "and output the final structured JSON."
    )
])
