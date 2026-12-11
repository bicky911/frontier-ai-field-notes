# Experiment status

**Last reviewed:** 2026-12-12  
**Repository:** [bicky911/frontier-ai-field-notes](https://github.com/bicky911/frontier-ai-field-notes)  
**Status:** First controlled Duck.ai comparison published; repeated trials and broader task coverage remain pending.

## What is in place

- Public project description and evaluation principles.
- Six draft tasks covering instruction following, structured extraction, retrieval, arithmetic, debugging, and ambiguity handling.
- A documented manual evaluation methodology.
- A local, no-network HTML recorder with JSON export.
- A frozen three-task prompt fixture, [pilot_tasks_v0.2.json](pilot_tasks_v0.2.json).
- A results index with both an exploratory pilot and a controlled comparison.

## Controlled comparison — prompt set v0.2

On 2026-12-12, three frozen prompts (T01, T02 and T04) were submitted unchanged to three displayed Duck.ai model labels: GPT-6 Luna, Claude Haiku 5.5, and gpt-oss 120B.

All nine runs completed in fresh chats. Web Search and Create Image were off. GPT-6 Luna and Claude Haiku 5.5 used Fast mode; gpt-oss 120B had no equivalent mode toggle.

The full raw answers, criterion-level scores, interface differences, and limitations are published in [results/duck-ai-controlled-comparison-v0.2-2026-12-12.md](results/duck-ai-controlled-comparison-v0.2-2026-12-12.md).

First-pass scores:
- GPT-6 Luna: 24/26 (92.3%); missed the T01 word-count limit.
- Claude Haiku 5.5: 26/26 (100%).
- gpt-oss 120B: 26/26 (100%).

These are scores from one run per task/model over a narrow three-task slice. They do **not** establish a general model ranking or reliability rate.

## Earlier exploratory six-task pilot

The earlier six-task exploration is documented in [results/duck-ai-exploratory-pilot-2026-12-12.md](results/duck-ai-exploratory-pilot-2026-12-12.md). It covered instruction following, JSON extraction, retrieval, arithmetic, coding, and ambiguity handling. Inputs were not byte-identical across model sessions and two gpt-oss responses were not fully captured, so it remains exploratory rather than controlled evidence.

## Next experiment

1. Repeat the frozen v0.2 prompts in independent fresh chats to estimate run-to-run consistency.
2. Keep identical prompts and visible settings wherever the interface permits; disclose the gpt-oss mode difference.
3. Expand the controlled fixture to retrieval, coding, and ambiguity-handling tasks.
4. Preserve every complete answer and score each predefined criterion with an evidence note.
5. Report access failures, refusals, rate limits, and capture gaps. Do not claim a winner from a tiny sample.

## Hard constraints

- No Arena API.
- No model API keys or paid model/API calls.
- No Arena credits.
- No invented model identities, responses, scores, or benchmark claims.
- No confidential preview material or personal data in public results.

## Cost disclosure

Duck.ai itself was used through its free anonymous interface. Browser automation was separately metered:
- Earlier exploratory six-task collection: approximately USD 2.112.
- Controlled v0.2 collection: USD 0.992.
- Total recorded automation spend across those collections: approximately USD 3.104.
- Remaining TinyFish wallet balance after the controlled collection: USD 0.224; automatic reload is off.

These are collection/automation costs, not model inference or API charges.

## Interpretation

This project is an independent, small-scale evaluation notebook. It is not an official benchmark, a statistically representative ranking, or an endorsement of any provider. Its value is transparent prompts, careful observations, and reproducible records—not a large headline score.
