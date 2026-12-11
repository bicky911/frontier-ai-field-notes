# Experiment status

**Last reviewed:** 2026-12-12  
**Repository:** [bicky911/frontier-ai-field-notes](https://github.com/bicky911/frontier-ai-field-notes)  
**Status:** Exploratory Duck.ai pilot published; controlled reproducible comparison remains pending.

## What is in place

- Public project description and evaluation principles.
- Six draft tasks covering instruction following, structured extraction, retrieval, arithmetic, debugging, and ambiguity handling.
- A documented manual evaluation protocol.
- A local, no-network HTML recorder with JSON export.
- A report template and a results index.
- A published exploratory Duck.ai report with captured transcripts and limitations.

## Latest exploratory pilot

On 2026-12-12, the six practical task scenarios were run in fresh anonymous Duck.ai chats using the displayed labels GPT-6 Luna, Claude Haiku 5.5, and gpt-oss 120B. Search and image tools were disabled where those controls were available.

The captured outputs and observations are published in [results/duck-ai-exploratory-pilot-2026-12-12.md](results/duck-ai-exploratory-pilot-2026-12-12.md).

This report is explicitly **exploratory, not a controlled comparative benchmark**:
- Prompt wording was shortened or rephrased between model sessions, so inputs were not byte-identical.
- The exact gpt-oss 120B outputs for T02 and T03 were not captured.
- Only one run per model/task was performed.
- The report makes no overall winner claim or comparative score table.

The earlier exploratory work is also acknowledged: Duck.ai had previously been used anonymously to test these same three model labels, but its full raw answers and per-check scoring had not been retained in the repository.

## Next experiment

The next publishable comparison should:

1. Freeze one exact task prompt file and send byte-identical prompts to every model.
2. Verify and record the exact model label and visible settings before each run.
3. Start a fresh chat for each task and model.
4. Preserve each complete answer immediately after generation.
5. Score each predefined criterion with an evidence note.
6. Repeat runs where access limits permit and report all failures, refusals, and capture gaps.

## Hard constraints

- No Arena API.
- No API keys or paid model/API calls.
- No Arena credits.
- No invented model identities, responses, scores, or benchmark claims.
- No confidential preview material or personal data in public results.

**Cost note:** Duck.ai was used through its free consumer interface. Automated browser collection was separately metered by the automation service; the exploratory collection consumed approximately USD 2.11 from its existing wallet. This is separate from model inference/API usage.

## Interpretation

This project is an independent, small-scale evaluation notebook. It is not an official benchmark, a statistically representative ranking, or an endorsement of any provider. Its value is transparent prompts, careful observations, and reproducible records—not a large headline score.
