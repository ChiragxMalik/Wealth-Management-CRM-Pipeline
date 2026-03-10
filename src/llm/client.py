from openai import OpenAI
from src.config import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE, MAX_TOKENS
from src.utils.logger import get_logger

logger = get_logger("llm.client")
client = OpenAI(api_key=OPENAI_API_KEY)

def call_llm(system_prompt: str, user_message: str) -> str:
    """
    Send a system + user message to the LLM.
    Returns the raw text response.
    """
    logger.info(f"Calling {MODEL_NAME} (temp={TEMPERATURE})...")

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        response_format={"type": "json_object"}  # enforce JSON mode
    )

    text = response.choices[0].message.content
    tokens_used = response.usage.total_tokens
    logger.info(f"Response received. Tokens used: {tokens_used}")

    return text
