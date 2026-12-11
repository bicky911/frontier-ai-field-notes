# Frontier AI Field Notes

Independent, reproducible experiments comparing AI models on practical tasks.

**Status: project setup. No benchmark results have been published yet.**

This repository is a personal evaluation notebook, not an official benchmark, academic study, or provider endorsement. Its purpose is to make model comparisons inspectable: readers should be able to see the exact task, model identifier, settings, scoring criteria, observations, and limitations.

## What I evaluate

- Instruction following and constraint adherence
- Reasoning and multi-step problem solving
- Coding, debugging, and test-driven repair
- Structured output and information extraction
- Tool use, when the same tools are available to each model
- Multimodal tasks, in separate reports when capabilities differ

## Evaluation principles

1. **Same task, comparable conditions.** Use the same task text and equivalent settings. Explain unavoidable differences.
2. **Identify the model precisely.** Record the provider, exact model/API identifier, date, and relevant version information. Do not rely on marketing names alone.
3. **Publish the method.** Include prompts, fixtures, scoring rules, run count, and relevant configuration.
4. **Separate observation from interpretation.** Report raw outcomes before drawing conclusions.
5. **Repeat stochastic tasks.** Aim for three independent runs when practical; disclose a smaller sample.
6. **Count failures.** Record refusals, timeouts, malformed output, tool errors, and incomplete responses. Do not silently discard them.
7. **Respect provider terms and privacy.** Never publish secrets, personal data, confidential preview outputs, or material that the provider prohibits redistributing.
8. **Do not invent scores.** Empty result tables mean no test has been run.

## Repository map

- [METHODOLOGY.md](METHODOLOGY.md) — procedure, scoring, and reporting rules
- [TASKS.md](TASKS.md) — initial task set and evaluation checks
- [templates/REPORT_TEMPLATE.md](templates/REPORT_TEMPLATE.md) — copy for each experiment
- [results/README.md](results/README.md) — published reports

## How to read a report

Each report should state:
- Experiment ID and date
- Provider and exact model identifier
- Interface/API and settings
- Task-set version and prompt text
- Number of runs and failures
- Per-task scores and supporting evidence
- Latency and token/cost data when available
- Limitations and reproducibility notes

A result is a measurement under the reported conditions, not a universal ranking of model intelligence.

## First planned experiment

The first experiment will use a small, fixed text-only task set to compare instruction adherence, structured extraction, long-context retrieval, reasoning, and code debugging. Model selection will depend on currently accessible models, terms of use, and transparent pricing.

No model has been tested for this repository yet.

## About

Maintained by [Bicky](https://github.com/bicky911), an independent software developer and AI experimenter.

The project is independent and is not affiliated with or endorsed by OpenAI, Anthropic, Google, Arena, or any other model provider.
