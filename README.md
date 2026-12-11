# Frontier AI Field Notes

Independent, reproducible experiments comparing AI models on practical tasks.

**Status: first controlled Duck.ai comparison published; repeated trials pending.** See [EXPERIMENT_STATUS.md](EXPERIMENT_STATUS.md) for the evidence log.

This is a personal evaluation notebook, not an official benchmark, academic study, or provider endorsement. The first pilot is designed for **free web interfaces and manual copy/paste**. It requires no API key, no paid API, and no Arena API.

## What I evaluate

- Instruction following and constraint adherence
- Reasoning and multi-step problem solving
- Coding, debugging, and test-driven repair
- Structured output and information extraction
- Retrieval and attention to detail
- Safe handling of ambiguous requests

## Start here — no API required

1. Read [RUN_MANUAL_PILOT.md](RUN_MANUAL_PILOT.md).
2. Open [manual-pilot.html](manual-pilot.html) in a desktop browser.
3. Choose a provider, enter the exact model label shown in its chat interface, and copy each task prompt.
4. Paste the prompt into a **new chat** on the provider's free web interface.
5. Paste the full response back into the local recorder and score the visible checks.
6. Export your results as JSON and keep them locally. No responses are automatically sent anywhere.

The recorder stores drafts in your browser's local storage. Its code makes no network requests and does not require an account or API key.

## Evaluation principles

1. **Same task, comparable conditions.** Use the same task text and equivalent settings. Explain unavoidable interface differences.
2. **Identify the model honestly.** Record the exact model label shown by the provider. If the interface does not disclose it, write "not disclosed"; do not guess.
3. **Publish the method.** Include prompts, task-set version, run count, and scoring rules.
4. **Separate model from product.** A free chat interface may add system prompts, tools, memory, routing, or changing model versions. Results describe that product experience, not a pure model-only test.
5. **Repeat when practical.** Aim for three independent runs; disclose a single-run pilot.
6. **Count failures.** Record refusals, errors, incomplete responses, and timeouts.
7. **Respect terms and privacy.** Do not publish confidential preview outputs, personal data, or material that providers prohibit redistributing.
8. **Do not invent scores.** No result is a benchmark result until tests are actually run.

## Repository map

- [EXPERIMENT_STATUS.md](EXPERIMENT_STATUS.md) — current progress, preliminary access notes, and evidence requirements
- [EXPERIMENT_STATUS.md](EXPERIMENT_STATUS.md) — current progress and next experiment
- [pilot_tasks_v0.2.json](pilot_tasks_v0.2.json) — frozen controlled prompt fixture
- [METHODOLOGY.md](METHODOLOGY.md) — procedure, scoring, and reporting rules
- [TASKS.md](TASKS.md) — six initial evaluation tasks
- [RUN_MANUAL_PILOT.md](RUN_MANUAL_PILOT.md) — step-by-step no-API instructions
- [manual-pilot.html](manual-pilot.html) — local copy/paste recorder
- [templates/REPORT_TEMPLATE.md](templates/REPORT_TEMPLATE.md) — reusable report template
- [results/README.md](results/README.md) — published reports

## First planned experiment

A small text-only comparison across three publicly accessible free chat interfaces, subject to availability and the model labels visible at the time of testing. The exact providers and models will be recorded before results are interpreted.

**No model has been tested for this repository yet.**

## About

Maintained by [Bicky](https://github.com/bicky911), an independent software developer and AI experimenter.

This project is independent and is not affiliated with or endorsed by OpenAI, Anthropic, Google, Arena, or any other model provider.
