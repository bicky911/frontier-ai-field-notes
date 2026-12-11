# Evaluation methodology

This document defines the minimum procedure for experiments published in Frontier AI Field Notes. It is intentionally modest: a small, transparent test is more useful than a large comparison with unclear controls.

## 1. Scope and claims

Reports compare specific model versions on specific tasks under documented conditions. They do not establish a universal measure of intelligence, prove that one model is best for every user, or substitute for independent scientific benchmarking.

Keep different task families separate. Do not combine reasoning, coding, instruction following, and multimodal performance into one overall score unless the weighting is declared in advance and the limitations are prominent.

## 2. Before running a test

Record the following before sending prompts:

- Experiment ID and task-set version
- Provider and interface (API, web app, or local runtime)
- Exact model identifier returned or documented by the provider
- Date and time (UTC)
- System prompt and task prompt
- Temperature, top-p, maximum output tokens, reasoning mode, and other exposed settings
- Tool definitions, permissions, and tool availability
- Context or conversation reset procedure
- Planned number of runs
- Scoring rules and expected outputs

If a provider does not expose a setting, record it as **not exposed** rather than guessing.

## 3. Fair comparison

- Use identical user prompts and fixtures across models wherever their capabilities allow.
- Use a fresh conversation for each independent run unless the task explicitly tests multi-turn memory.
- Keep system instructions equivalent. If a provider requires a different wrapper, disclose it.
- Do not give one model extra hints, retries, tools, or context.
- If a model cannot support a required modality or tool, mark the task **not applicable**; do not score it as a failure.
- Do not compare web-app output with API output as though the interfaces were identical.
- Record provider-side errors separately from model-quality errors.

## 4. Repeated runs

For stochastic tasks, target three independent runs per model and task when budget and access permit. If only one run is affordable, label the result **single-run observation** and do not imply statistical reliability.

Do not keep rerunning until a preferred answer appears. Predefine the run count. Record every attempted run, including failures and refusals.

## 5. Scoring

Use task-specific checks. Prefer exact, objective checks where possible (for example, whether JSON parses or whether code passes a supplied test).

For qualitative criteria, use this common scale:

| Score | Meaning |
|---:|---|
| 0 | Incorrect, missing, or violates a critical requirement |
| 1 | Partially correct; meaningful omissions or defects |
| 2 | Correct and satisfies the stated criterion |

Every score must have a short evidence note. Do not assign scores based solely on fluency, confidence, verbosity, or style.

For each task, publish the criterion-level scores and the raw result or a lawful, privacy-safe excerpt. If a total is calculated, show the formula and denominator. Keep task-family totals separate.

## 6. Measurements

Record, when available:

- Time to first token and total response time
- Input and output tokens
- Provider-reported cost or independently calculated cost, identifying the rate source and date
- Tool calls and tool errors
- Context limit or truncation observations

Do not estimate missing values without labeling them as estimates. Do not compare latency across different networks or interfaces without qualification.

## 7. Reporting failures and refusals

Record timeouts, rate limits, malformed structured output, incomplete answers, tool-call failures, and refusals. Distinguish safety refusals from unrelated errors. Do not try to bypass safeguards; tests should remain within provider policies.

## 8. Reproducibility and publication

Each report should include enough information for another person to reproduce the task, subject to provider access and terms. Include task-set version or commit hash, prompts, settings, scoring rules, run counts, and limitations.

Never commit:
- API keys, access tokens, cookies, or credentials
- Personal or confidential documents
- Private user conversations without explicit permission
- Proprietary preview outputs when redistribution is prohibited
- Provider-internal or non-public information

If results cannot lawfully be reproduced or published, describe the method at a high level and omit restricted material.

## 9. Interpretation

Use language such as:
- "On this task set, under these settings..."
- "In three recorded runs..."
- "The model passed 4 of 5 checks..."

Avoid unsupported claims such as:
- "The smartest model"
- "Beats every frontier model"
- "The definitive benchmark"

A report should state what it does **not** establish.
