# Run the Arena pilot on Windows

This runner keeps your API key on your own computer. Never send the key in chat, commit it to GitHub, or put it in screenshots.

## What this pilot does

- Makes one read-only request to list the models available to your Arena key.
- After three direct model IDs are selected, sends the six fixed prompts in pilot_tasks.json to each model.
- Default run: 3 models x 6 tasks x 1 run = 18 inference requests.
- Requests are sequential, capped at 384 output tokens each, and are not automatically retried.
- Saves raw responses, model IDs, token usage, latency, errors, and trace IDs under the local runs folder.
- It does not guess API cost. Check the Arena Usage page for actual spend.

## Requirements

- Windows 10/11
- Python 3.10 or newer (the Python launcher command is py -3)
- An Arena API key from the Arena dashboard

## Step 1 — Download the repository

Open the repository on GitHub, choose Code, then Download ZIP. Extract the ZIP to a folder such as Downloads\frontier-ai-field-notes-main.

## Step 2 — List available models (no inference spending)

Open the extracted folder in File Explorer and double-click list-models.bat.

A terminal opens and asks for your Arena API key. Paste it there. The input is hidden while typing. Press Enter.

This calls only GET /v1/models. It does not send prompts to models. It prints available model IDs and saves the full response as model_catalogue.json in the folder.

Do not upload or commit your API key. The catalogue file should not contain the key, but check it before sharing if you are concerned about account metadata.

## Step 3 — Choose three model IDs

Share model_catalogue.json in the chat. We will inspect availability and any returned pricing/metadata, then select three direct models with a meaningful cost/intelligence spread.

The selected_models.txt file is intentionally blank until those IDs are chosen. Do not guess model IDs.

## Step 4 — Run the bounded pilot

After selected_models.txt contains exactly three approved model IDs, double-click run-pilot.bat.

Enter your API key again when prompted. The input is hidden. The script sends 18 requests by default (one run per task and model). Each request has a maximum of 384 output tokens.

No automatic retry is performed. Failed calls are logged. Review the Arena Usage page after the run to confirm actual spend before doing any larger experiment.

## Step 5 — Return the results

Upload the JSONL results file and its matching manifest JSON from the runs folder into this chat. The JSONL contains prompts' outputs and usage metadata, but no API key.

We will check the outputs against the published criteria, note limitations, calculate task-level results, and prepare a report. Nothing will be described as a benchmark winner based on a single run.

## Privacy and preview restrictions

Arena's terms state that prompts and outputs are sent to third-party model providers and that some providers may retain or use them, including for training. This pilot therefore uses only fictional, synthetic tasks. Do not add personal, business-confidential, or sensitive data.

Do not publish confidential preview model outputs if Arena or the model provider prohibits redistribution. If a model is under a restricted preview, we can keep its raw output private and publish only permitted aggregate observations.
