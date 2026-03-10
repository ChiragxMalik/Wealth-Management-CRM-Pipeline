import argparse
import json
from pathlib import Path

from src.config import OUTPUT_DIR
from src.schemas import TranscriptResult
from src.pipeline.extractor import extract_crm_data
from src.pipeline.email_generator import generate_email
from src.utils.loader import load_transcripts
from src.utils.logger import get_logger

logger = get_logger("main")

def process_transcript(transcript: dict) -> TranscriptResult:
    tid = transcript["id"]
    content = transcript["content"]

    # Step 1: Extract CRM data
    extraction = extract_crm_data(tid, content)

    # Step 2: Generate follow-up email using extraction as context
    extraction_json = json.dumps(extraction.model_dump(), indent=2, ensure_ascii=False)
    email = generate_email(tid, content, extraction_json)

    # Step 3: Assemble final result
    return TranscriptResult(
        transcript_id=tid,
        client_name=extraction.client_name,
        crm_updates=extraction.crm_updates,
        action_items=extraction.action_items,
        flagged_for_review=extraction.flagged_for_review,
        follow_up_email=email,
    )

def main():
    parser = argparse.ArgumentParser(description="Verlo CRM Extraction Pipeline")
    parser.add_argument("--transcript", type=str, help="Process a single transcript (e.g. 'transcript_a')")
    args = parser.parse_args()

    transcripts = load_transcripts(single=args.transcript)
    logger.info(f"Loaded {len(transcripts)} transcript(s)")

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(exist_ok=True)

    for transcript in transcripts:
        result = process_transcript(transcript)

        # Save output
        output_path = output_dir / f"{transcript['id']}_result.json"
        output_json = json.dumps(result.model_dump(), indent=2, ensure_ascii=False)
        output_path.write_text(output_json, encoding="utf-8")
        logger.info(f"Saved: {output_path}")

    logger.info("Pipeline complete.")

if __name__ == "__main__":
    main()
