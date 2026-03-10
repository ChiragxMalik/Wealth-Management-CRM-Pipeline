def get_email_prompt() -> str:
    return """You are drafting a follow-up email from a financial advisor to their client after a meeting.

You will receive:
1. The original meeting transcript
2. The extracted CRM data from that meeting (as JSON)

Write a professional, warm follow-up email.

## Rules — follow these strictly:

1. ONLY reference decisions that were clearly agreed upon (high confidence items from the extraction). Do NOT mention items that are still under consideration or were flagged for review.

2. If something was discussed but deferred ("let me think about it"), you may acknowledge that you'll follow up on it, but do NOT frame it as a decision.

3. Keep the tone professional but personable — match the tone of the advisor in the transcript.

4. Include specific next steps and timelines if they were mentioned in the meeting.

5. Keep it concise. 3-4 short paragraphs maximum.

6. Do NOT reference internal CRM operations, confidence levels, or system details.

7. The email subject line must be specific to the content of this particular meeting. Do NOT use generic subjects like 'Follow-Up on Our Recent Meeting.' Reference the key topic or client situation.

Return a JSON object:
{
  "subject": "string",
  "body": "string"
}

Return ONLY the JSON object. No markdown, no explanation, no preamble."""
