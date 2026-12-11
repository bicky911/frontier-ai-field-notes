# Manual evaluation methodology (no API)

This document defines the minimum procedure for experiments published in Frontier AI Field Notes. The first pilot uses free, browser-based chat interfaces and manual copy/paste. It does not require an API key, Arena API, paid API calls, or code execution.

## 1. What is being compared?

A free web interface is a complete product, not a transparent model endpoint. It may add hidden system instructions, routing, tools, memory, safety layers, retrieval, or product-specific formatting. Model versions and usage limits may change.

Therefore, report findings as:

> "This provider's free chat interface, displaying model label X, responded this way on date Y."

Do not claim that the result isolates a base model unless the interface exposes and documents the exact model and relevant settings.

## 2. Before running

For each provider/interface, record:

- Provider and public chat URL
- Exact model label displayed in the interface
- If no exact label is shown, record "not disclosed"
- Date and time (UTC)
- Whether the account tier is free
- Visible modes or settings (for example, reasoning mode)
- Whether web search, code execution, custom instructions, memory, and tools are enabled
- Any message limits, model switching, or fallback behaviour observed

Do not claim an interface is using a particular model based only on a product name, social post, or guess.

## 3. Fair manual procedure

For each task and each interface:

1. Start a new, temporary chat.
2. Disable optional tools (web search, connectors, actions, code execution) where the interface permits.
3. Do not add custom system instructions, personal context, or extra hints.
4. Copy the exact task prompt from TASKS.md or manual-pilot.html.
5. Submit it unchanged.
6. Paste the full answer into the local recorder.
7. Score each criterion using the task-specific checks.
8. Record any visible model switch, refusal, error, rate limit, or truncation.

If a setting cannot be disabled, record that difference. Never use connected tools to send messages, change accounts, make purchases, or take external actions during a benchmark task.

## 4. Runs and order

The first pilot uses one run per model per task. This is a screening exercise, not a statistically reliable benchmark. For stronger results, repeat each task three times in fresh chats.

Rotate the order of models between tasks where practical. Do not rerun a task simply because the answer was disappointing. Record every run and failure.

## 5. Scoring

Use task-specific checks. For qualitative criteria, score each criterion:

| Score | Meaning |
|---:|---|
| 0 | Incorrect, missing, or violates a critical requirement |
| 1 | Partially correct; meaningful omissions or defects |
| 2 | Correct and satisfies the criterion |

For binary checks, award 2 when met and 0 when not met. Use 1 only when the criterion is genuinely partial. Every score should have an evidence note.

Do not score fluency, confidence, length, or stylistic preference as correctness. Report the score and raw response together.

## 6. Cost, usage, and latency

- Do not use paid API calls for the no-API pilot.
- Record whether the interface is on a free tier and any visible usage restrictions.
- Manual wall-clock timing is optional and should be labelled approximate.
- Do not estimate hidden token counts, API cost, or backend compute.
- If a product changes models or switches to a fallback, document the observation.

## 7. Failures, refusals, and incomplete outputs

Record rate limits, timeouts, model-switch notices, blank answers, truncation, malformed JSON, and refusals. Distinguish product access problems from answer-quality problems. Do not bypass safety systems.

## 8. Reproducibility and publication

Publish the prompt, task-set version, displayed model label, date, visible settings, run count, scoring rules, result excerpts, and limitations.

Never publish:
- API keys, access tokens, cookies, or credentials
- Personal, confidential, or sensitive documents
- Private conversations without permission
- Confidential preview outputs if redistribution is prohibited
- Provider-internal or non-public information

The local HTML recorder stores results in browser local storage until you export them. The page makes no network requests. Exported JSON is saved to your computer; check it before publishing.

## 9. Interpretation

Use careful phrasing:
- "In this single-run pilot..."
- "The free web interface displayed model label X..."
- "The answer met 4 of 5 checks under these conditions..."

Avoid claims such as:
- "The smartest model"
- "Beats every frontier model"
- "The definitive benchmark"

This small manual evaluation is a learning and documentation exercise, not a replacement for established public benchmarks.
