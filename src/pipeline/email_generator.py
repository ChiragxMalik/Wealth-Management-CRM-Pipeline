from src.llm.client import call_llm
from src.llm.parser import parse_and_validate
from src.prompts.email import get_email_prompt
from src.schemas import FollowUpEmail
from src.utils.logger import get_logger

logger = get_logger("pipeline.email_generator")

def generate_email(
    transcript_id: str,
    transcript_content: str,
    extraction_json: str
) -> FollowUpEmail:
    """
    Generate a follow-up email using the transcript and extracted data.
    """
    logger.info(f"Generating follow-up email for {transcript_id}...")

    system_prompt = get_email_prompt()
    user_message = (
        f"## Meeting Transcript\n\n{transcript_content}\n\n"
        f"## Extracted CRM Data\n\n{extraction_json}"
    )

    raw_response = call_llm(system_prompt, user_message)
    result = parse_and_validate(raw_response, FollowUpEmail)

    logger.info(f"{transcript_id}: Email generated — subject: {result.subject}")

    return result
