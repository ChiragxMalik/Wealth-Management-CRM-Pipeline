from src.llm.client import call_llm
from src.llm.parser import parse_and_validate
from src.prompts.extraction import get_extraction_prompt
from src.schemas import CRMFieldUpdate, ActionItem, FlaggedItem
from src.utils.logger import get_logger
from pydantic import BaseModel
from datetime import date

logger = get_logger("pipeline.extractor")

class ExtractionResult(BaseModel):
    client_name: str
    crm_updates: list[CRMFieldUpdate]
    action_items: list[ActionItem]
    flagged_for_review: list[FlaggedItem]

def extract_crm_data(transcript_id: str, transcript_content: str) -> ExtractionResult:
    """
    Run CRM extraction on a single transcript.
    """
    logger.info(f"Extracting CRM data from {transcript_id}...")
    
    current_date = date.today().isoformat()
    system_prompt = get_extraction_prompt(current_date)
    user_message = f"Analyze this meeting transcript:\n\n{transcript_content}"

    raw_response = call_llm(system_prompt, user_message)
    result = parse_and_validate(raw_response, ExtractionResult)

    logger.info(
        f"{transcript_id}: {len(result.crm_updates)} updates, "
        f"{len(result.action_items)} actions, "
        f"{len(result.flagged_for_review)} flagged"
    )

    return result
