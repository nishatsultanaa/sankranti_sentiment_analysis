import os
import logging
from typing import List
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.exceptions import OutputParserException
from google.api_core.exceptions import GoogleAPIError

from schemas import (
    RegionAnalysisOutput,
    SourceIdentificationOutput,
    FinalConsolidatedReport,
)
from prompts import (
    REGION_IDENTIFICATION_PROMPT,
    WEBSITE_IDENTIFICATION_PROMPT,
    CONSOLIDATION_PROMPT,
)

logger = logging.getLogger(__name__)


class SankranthiSentimentPipeline:
    """Modular LangChain pipeline for Sankranthi regional sentiment analysis."""

    def __init__(self, model_name="gemini-3.5-flash-lite", temperature: float = 0.2):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "GOOGLE_API_KEY is missing. Set it in your environment or .env file."
            )

        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=temperature,
            max_retries=3,
        )

        self.region_chain = (
            REGION_IDENTIFICATION_PROMPT
            | self.llm.with_structured_output(RegionAnalysisOutput)
        ).with_retry(stop_after_attempt=3)

        self.source_chain = (
            WEBSITE_IDENTIFICATION_PROMPT
            | self.llm.with_structured_output(SourceIdentificationOutput)
        ).with_retry(stop_after_attempt=3)

        self.consolidation_chain = (
            CONSOLIDATION_PROMPT
            | self.llm.with_structured_output(FinalConsolidatedReport)
        ).with_retry(stop_after_attempt=3)

    def run(self, states: List[str]) -> FinalConsolidatedReport:
        """Executes sub-tasks (a) -> (b) -> (c) -> (d) sequentially."""
        if not states:
            raise ValueError("States list cannot be empty.")

        states_str = ", ".join(states)

        try:
            logger.info("Executing Sub-task A: Identifying business regions...")
            region_result: RegionAnalysisOutput = self.region_chain.invoke(
                {"states": states_str}
            )

            logger.info("Executing Sub-task B: Identifying sentiment websites...")
            source_result: SourceIdentificationOutput = self.source_chain.invoke(
                {"region_analysis": region_result.model_dump_json(indent=2)}
            )

            logger.info("Executing Sub-tasks C & D: Consolidating into structured JSON...")
            final_report: FinalConsolidatedReport = self.consolidation_chain.invoke(
                {
                    "states": states_str,
                    "region_analysis": region_result.model_dump_json(indent=2),
                    "source_analysis": source_result.model_dump_json(indent=2),
                }
            )

            return final_report

        except OutputParserException as e:
            logger.error(f"Structured output parsing failed: {e}")
            raise RuntimeError("Model output failed schema validation.") from e
        except GoogleAPIError as e:
            logger.error(f"Gemini API communication error: {e}")
            raise RuntimeError("Failed to communicate with Gemini API.") from e
        except Exception as e:
            logger.exception(f"Unexpected error in sentiment pipeline: {e}")
            raise
