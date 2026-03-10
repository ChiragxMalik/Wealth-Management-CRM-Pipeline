# Write-Up

## Prompt Engineering Approach
The real challenge isn't extraction - it's knowing when not to extract. for example, Linda Chen is thinking out loud, not giving instructions. The Patels argue and then compromise. David Williams cracks a joke. If the system treats all of these the same way, it fails.

So I built a single reusable prompt with explicit rules: don't extract deferred decisions, only capture the final compromise in negotiations, and ignore jokes. The same prompt handles all four transcripts without modification  and because the rules are generalized, it works on new, messy or loosely structured transcripts just as well (I also tested it on additional AI generated transcripts)

The pipeline makes two LLM calls, one for structured JSON extraction, one for the follow-up email because precise data extraction and warm client-facing writing are different objectives that benefit from focused prompts. I also ran into the LLM producing random dates for relative references, so the current date is injected dynamically to prevent incorrect resolution of relative dates.

The system is modular like swapping the LLM provider means changing one file, and prompts live in their own directory separate from pipeline logic so they're easy to iterate on without breaking anything. I kept the codebase deliberately simple and well-separated, which also made it easier to debug and stopped the AI from over-engineering things.

## Confidence Threshold for Human Review
I noticed early on that confidence and significance need to be treated as separate dimensions. Robert Johnson explicitly asks to go from 60/40 to 100% equity, there's no ambiguity about what he wants, so extraction confidence is high. But auto-executing a move that drastic without a human checking it would be reckless.

So the system flags on two independent axes: anything below high confidence gets flagged automatically, and any allocation shift over 20% gets flagged regardless of confidence. That threshold is configurable, not hardcoded. In wealth management, a five-minute review costs nothing.

## Scaling to 1,000 Transcripts/Day
The first thing that breaks is speed. Two LLM calls per transcript at 3–10 seconds each means hours of waiting if you process them one by one. The fix is parallel processing with a job queue and concurrency limits to respect API rate limits. For non-urgent transcripts, OpenAI's Batch API cuts costs by 50% with a 24-hour turnaround.

The other problem is reliability. At volume, API timeouts and malformed outputs are inevitable. So you'd need retries with backoff, validation on every response, and a way to surface failed transcripts for manual review instead of silently dropping them.