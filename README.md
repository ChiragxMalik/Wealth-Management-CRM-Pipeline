# Wealth Management CRM Pipeline

Processes wealth management meeting transcripts to extract CRM updates, action items, and generate follow-up emails.

## Setup

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
# add your OpenAI API key to .env
cp .env .env.example # Optional if no .env exists
```

## Run

```bash
# Process all transcripts
python -m src.main

# Process a single transcript
python -m src.main --transcript transcript_a
```

## Output

Results are saved to `output/` as JSON files, one per transcript.
If you want to test a new transcript, simply add it to the `transcripts/` directory and run the pipeline. No specific format is required.

## Project Structure

```text
├── README.md
├── writeup.md
├── requirements.txt
├── transcripts/
│   ├── transcript_a.txt
│   ├── transcript_b.txt
│   ├── transcript_c.txt
│   └── transcript_d.txt
├── output/              # generated results go here
├── src/
│   ├── main.py          # entry point — orchestrates the pipeline
│   ├── config.py        # model name, temperature, thresholds, etc.
│   ├── schemas.py       # Pydantic models for all outputs
│   ├── prompts/
│   │   ├── extraction.py # system prompt for CRM extraction
│   │   └── email.py     # system prompt for follow-up email
│   ├── llm/
│   │   ├── client.py    # thin wrapper around OpenAI SDK
│   │   └── parser.py    # JSON parsing + validation with Pydantic
│   ├── pipeline/
│   │   ├── extractor.py # calls LLM, returns structured CRM data
│   │   └── email_generator.py # calls LLM, returns draft email
│   └── utils/
│       ├── loader.py    # reads transcript files
│       └── logger.py    # logging setup
```
