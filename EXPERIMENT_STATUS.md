# Experiment status

**Last reviewed:** 2026-12-12  
**Repository:** [bicky911/frontier-ai-field-notes](https://github.com/bicky911/frontier-ai-field-notes)  
**Status:** Setup complete; reproducible results still pending.

## What is in place

- Public project description and evaluation principles.
- Six fixed draft tasks covering instruction following, structured extraction, retrieval, arithmetic, debugging, and ambiguity handling.
- A documented manual evaluation protocol.
- A local, no-network HTML recorder with JSON export.
- A report template and a results directory.

## Preliminary access check (not a benchmark)

An earlier exploratory session confirmed that Duck.ai could be used without signing in and displayed these model labels:

- GPT-6 Luna
- Claude Haiku 5.5
- gpt-oss 120B

The exploratory session ran the six-task set against all three displayed model labels: GPT-6 Luna, Claude Haiku 5.5, and gpt-oss 120B. We discussed qualitative observations from those runs. However, the full raw responses and a complete per-criterion scoring record were not preserved in this repository. The tests did happen, but the surviving record is insufficient for an independently reproducible score table. They are therefore documented as an exploratory pilot, **not published as benchmark results**, and are not used to declare a winner.

This distinction is intentional: incomplete notes are not reproducible evidence.

## Next experiment

The next publishable run should:

1. Use three models that are actually accessible through free public chat interfaces at the time of testing.
2. Record the exact displayed model label, date, interface, visible settings, and any routing or fallback notices.
3. Run all six unchanged tasks in fresh chats.
4. Preserve the complete responses and score each task check with an evidence note.
5. Report access failures, refusals, malformed output, and missing model disclosures.
6. Publish only material that can be shared under the provider's terms.

## Hard constraints

- No Arena API.
- No API keys or paid model/API calls.
- No Arena credits.
- No invented model identities, responses, scores, or benchmark claims.
- No confidential preview material or personal data in public results.

## Interpretation

This project is an independent, small-scale evaluation notebook. It is not an official benchmark, a statistically representative ranking, or an endorsement of any provider. Its value is transparent prompts, careful observations, and reproducible records—not a large headline score.
