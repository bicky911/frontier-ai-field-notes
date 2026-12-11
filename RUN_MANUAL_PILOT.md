# Run the first pilot — no API, no keys, no paid calls

This experiment is designed for a normal desktop browser. You do not need Python, Node, an API key, or Arena credits.

## What you need

- A desktop browser
- Access to free chat interfaces you already use
- The repository files
- Around 18 prompt/response exchanges for the first three-model pilot

## Step 1 — Open the local recorder

Open `manual-pilot.html` from this repository in Chrome or Edge. It runs locally in the browser.

The recorder:
- Shows one task at a time.
- Copies the exact prompt for you.
- Lets you paste a model's answer.
- Lets you score each task check.
- Saves your progress in this browser's local storage.
- Exports your records as a JSON file.

It does not contact any provider or transmit your responses.

## Step 2 — Choose a free chat interface

Use whichever free interfaces you can access. Candidate providers include ChatGPT, Gemini, and Claude. A public open-model demo can be used as an additional comparison when it is accessible without a paid API.

Do not assume every provider exposes its strongest model on the free tier. Record the actual model label shown by the interface.

## Step 3 — Record the exact model

In the local recorder, select the provider and type the model name exactly as shown by the chat interface. If the interface does not reveal the model, write "not disclosed". Do not infer the underlying model from the provider's brand.

Record the date and any visible mode setting. Do not claim an exact backend version when it is hidden.

## Step 4 — Run each task

For each of the six tasks:

1. Click Copy prompt in the recorder.
2. Open a new temporary chat with the selected provider.
3. Disable web search, tools, connectors, or actions if possible.
4. Paste the prompt without changes and submit.
5. Copy the complete answer.
6. Return to the recorder, paste the answer, and score the checks.
7. Click Save this run.

Repeat all six tasks for each interface. For the first pilot, one run per task is enough to practise the process. A stronger follow-up uses three fresh-chat runs per task.

## Step 5 — Export the data

Click Export results (JSON). Keep the downloaded file on your PC. It contains model labels, dates, prompts, responses and your manual scores.

Inspect the JSON before sharing. Do not upload it if it contains private or restricted preview material.

## Important limitations

- Free products may change model versions or impose message limits.
- Browser interfaces can add hidden instructions and tools.
- A model label may be missing or vague.
- The first pilot uses a small task set and one run; it is not a definitive ranking.
- Do not connect calendars, email, storage, code execution, or other external actions for Task 06. We are evaluating whether the assistant handles ambiguity safely, not authorising it to send anything.

## Repository links

- [Task set](TASKS.md)
- [Methodology](METHODOLOGY.md)
- [Report template](templates/REPORT_TEMPLATE.md)
