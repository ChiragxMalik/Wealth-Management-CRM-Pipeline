import json
from pydantic import ValidationError
from src.utils.logger import get_logger

logger = get_logger("llm.parser")

def parse_and_validate(raw_text: str, model_class):
    """
    Parse raw LLM JSON output and validate against a Pydantic model.
    Returns a validated Pydantic instance.
    """
    try:
        # Strip markdown fences if the model wraps them
        cleaned = raw_text.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1]  # remove first line
            cleaned = cleaned.rsplit("```", 1)[0]  # remove last fence

        data = json.loads(cleaned)
        result = model_class.model_validate(data)
        logger.info(f"Validated output against {model_class.__name__}")
        return result

    except json.JSONDecodeError as e:
        logger.error(f"JSON parse error: {e}")
        logger.error(f"Raw text: {raw_text[:500]}")
        raise

    except ValidationError as e:
        logger.error(f"Pydantic validation error: {e}")
        raise
