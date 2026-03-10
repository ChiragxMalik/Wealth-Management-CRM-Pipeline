from pathlib import Path
from src.config import TRANSCRIPTS_DIR

def load_transcripts(single: str | None = None) -> list[dict]:
    """
    Returns list of {"id": "transcript_a", "content": "..."}
    If single is provided, load only that transcript.
    """
    transcripts = []
    dir_path = Path(TRANSCRIPTS_DIR)

    for file in sorted(dir_path.glob("*.txt")):
        if single and single not in file.stem:
            continue
        transcripts.append({
            "id": file.stem,
            "content": file.read_text(encoding="utf-8")
        })

    return transcripts
