import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o-mini" # Using gpt-4o-mini to be cost-effective as per plan stack choice
TEMPERATURE = 0.2          # low temp for consistent structured extraction
MAX_TOKENS = 4096

# Confidence thresholds
HUMAN_REVIEW_THRESHOLD = "high"
CONFIDENCE_LEVELS = ["high", "medium", "low"]

# Paths
TRANSCRIPTS_DIR = "transcripts"
OUTPUT_DIR = "output"
