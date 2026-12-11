#!/usr/bin/env python3
"""Run a small, logged comparison against Arena's OpenAI-compatible API.

The API key is prompted locally with input hidden. It is never written to disk.
Only direct model IDs are supported; the Arena router is intentionally excluded
because it does not identify the underlying model for each response.
"""
from __future__ import annotations

import argparse
import getpass
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_URL = "https://api.arena.ai/v1"
TASKS_PATH = Path(__file__).with_name("pilot_tasks.json")
DEFAULT_MODELS_PATH = Path(__file__).with_name("selected_models.txt")
RUNS_DIR = Path(__file__).with_name("runs")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_api_key() -> str:
    key = os.environ.get("ARENA_API_KEY", "").strip()
    if not key:
        key = getpass.getpass("Arena API key (input hidden; never paste it into chat): ").strip()
    if not key:
        raise SystemExit("No API key supplied.")
    return key


def http_json(url: str, api_key: str, payload: dict[str, Any] | None = None) -> tuple[dict[str, Any], dict[str, str], float]:
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
    data = None
    method = "GET"
    if payload is not None:
        method = "POST"
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            raw = response.read().decode("utf-8", errors="replace")
            elapsed = time.perf_counter() - started
            parsed = json.loads(raw) if raw else {}
            if not isinstance(parsed, dict):
                parsed = {"_raw": parsed}
            return parsed, {k.lower(): v for k, v in response.headers.items()}, elapsed
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            parsed = {"error": {"message": raw[:2000]}}
        if not isinstance(parsed, dict):
            parsed = {"_raw": parsed}
        parsed["_http_status"] = exc.code
        return parsed, {k.lower(): v for k, v in exc.headers.items()}, time.perf_counter() - started
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"_network_error": str(exc)}, {}, time.perf_counter() - started


def list_models(api_key: str) -> None:
    data, headers, elapsed = http_json(f"{BASE_URL}/models", api_key)
    if "_network_error" in data or "_http_status" in data:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        raise SystemExit("Model-list request failed. No model requests were sent.")
    models = data.get("data", [])
    if not isinstance(models, list):
        print(json.dumps(data, indent=2, ensure_ascii=False))
        raise SystemExit("Unexpected model-list response format.")
    out = Path(__file__).with_name("model_catalogue.json")
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nAvailable models returned: {len(models)}")
    print(f"Read-only request completed in {elapsed:.2f}s.")
    print(f"Full catalogue saved to: {out}")
    print("\nMODEL ID | PROVIDER / OWNER")
    print("-" * 76)
    for item in models:
        if not isinstance(item, dict):
            continue
        model_id = item.get("id", "(missing id)")
        owner = item.get("owned_by") or item.get("provider") or "(provider not stated)"
        print(f"{model_id} | {owner}")
        extra = {k: v for k, v in item.items() if k not in {"id", "object", "owned_by"}}
        if extra:
            print("  metadata:", json.dumps(extra, ensure_ascii=False))
    print("\nNo model inference requests were made; this discovery step does not run prompts.")


def load_models(path: Path) -> list[str]:
    if not path.exists():
        raise SystemExit(f"Missing model list: {path}")
    values = []
    for line in path.read_text(encoding="utf-8").splitlines():
        value = line.strip()
        if value and not value.startswith("#"):
            values.append(value)
    if len(values) != 3:
        raise SystemExit(f"Put exactly three direct model IDs in {path.name}; found {len(values)}.")
    if len(set(values)) != 3:
        raise SystemExit("The three model IDs must be different.")
    if any("router" in value.lower() for value in values):
        raise SystemExit("Router IDs are excluded. Use three direct model IDs for identifiable results.")
    return values


def load_tasks() -> list[dict[str, Any]]:
    if not TASKS_PATH.exists():
        raise SystemExit(f"Missing task file: {TASKS_PATH}")
    tasks = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
    if not isinstance(tasks, list) or not tasks:
        raise SystemExit("pilot_tasks.json must contain a non-empty task list.")
    return tasks


def extract_answer(data: dict[str, Any]) -> tuple[str, str | None, str | None]:
    choices = data.get("choices")
    if isinstance(choices, list) and choices:
        choice = choices[0] if isinstance(choices[0], dict) else {}
        message = choice.get("message") or {}
        content = message.get("content", "")
        if isinstance(content, list):
            content = json.dumps(content, ensure_ascii=False)
        elif not isinstance(content, str):
            content = str(content)
        refusal = message.get("refusal")
        if refusal and not content:
            content = str(refusal)
        return content, choice.get("finish_reason"), refusal
    return "", None, None


def run_experiment(models: list[str], runs_per_task: int, max_tokens: int, delay: float) -> None:
    tasks = load_tasks()
    api_key = read_api_key()
    RUNS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log_path = RUNS_DIR / f"arena-pilot-{stamp}.jsonl"
    manifest_path = RUNS_DIR / f"arena-pilot-{stamp}-manifest.json"

    manifest = {
        "experiment": "Arena direct-model pilot",
        "started_at_utc": utc_now(),
        "models": models,
        "task_ids": [t["id"] for t in tasks],
        "runs_per_task": runs_per_task,
        "max_tokens": max_tokens,
        "interface": "Arena OpenAI-compatible POST /v1/chat/completions",
        "api_key_saved": False,
        "note": "One request per model/task/run; no automatic retries. Provider defaults are used for settings not explicitly set.",
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    total = len(models) * len(tasks) * runs_per_task
    completed = 0
    succeeded = 0
    failed = 0
    print(f"\nStarting {total} bounded requests ({len(models)} models x {len(tasks)} tasks x {runs_per_task} run).")
    print(f"Maximum requested output: {max_tokens} tokens per request.")
    print(f"Results will be saved locally to: {log_path}")
    print("No automatic retries are performed.\n")

    with log_path.open("w", encoding="utf-8") as log:
        for run_index in range(runs_per_task):
            for task_index, task in enumerate(tasks):
                # Rotate model order across tasks to reduce fixed order effects.
                offset = (task_index + run_index) % len(models)
                ordered_models = models[offset:] + models[:offset]
                for model_id in ordered_models:
                    completed += 1
                    request_payload = {
                        "model": model_id,
                        "messages": [{"role": "user", "content": task["prompt"]}],
                        "max_tokens": max_tokens,
                    }
                    response, headers, elapsed = http_json(
                        f"{BASE_URL}/chat/completions", api_key, request_payload
                    )
                    answer, finish_reason, refusal = extract_answer(response)
                    usage = response.get("usage")
                    actual_model = response.get("model")
                    error = response.get("error")
                    ok = bool(answer) and not error and "_network_error" not in response and "_http_status" not in response
                    record = {
                        "timestamp_utc": utc_now(),
                        "task_id": task["id"],
                        "task_category": task["category"],
                        "requested_model": model_id,
                        "returned_model": actual_model,
                        "run_number": run_index + 1,
                        "http_status": response.get("_http_status", 200 if ok else None),
                        "latency_seconds": round(elapsed, 3),
                        "finish_reason": finish_reason,
                        "refusal": refusal,
                        "usage": usage,
                        "trace_id": headers.get("x-arena-trace-id"),
                        "answer": answer,
                        "error": error or response.get("_network_error"),
                    }
                    log.write(json.dumps(record, ensure_ascii=False) + "\n")
                    log.flush()
                    if ok:
                        succeeded += 1
                        usage_text = ""
                        if isinstance(usage, dict):
                            usage_text = f", tokens={usage.get('total_tokens', 'n/a')}"
                        print(f"[{completed}/{total}] OK  {task['id']} | {model_id} | {elapsed:.2f}s{usage_text}")
                    else:
                        failed += 1
                        print(f"[{completed}/{total}] ERR {task['id']} | {model_id} | {json.dumps(error or response, ensure_ascii=False)[:300]}")
                    if delay > 0 and completed < total:
                        time.sleep(delay)

    manifest["finished_at_utc"] = utc_now()
    manifest["requests_total"] = total
    manifest["requests_succeeded"] = succeeded
    manifest["requests_failed"] = failed
    manifest["results_file"] = str(log_path)
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\nPilot finished.")
    print(f"Successful responses: {succeeded}/{total}")
    print(f"Failed responses: {failed}/{total}")
    print(f"Raw outputs: {log_path}")
    print(f"Run manifest: {manifest_path}")
    print("Review the Arena Usage page for actual billed spend; the script does not guess prices.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Discover Arena models or run a small direct-model evaluation.")
    parser.add_argument("--list-models", action="store_true", help="List models available to this key. This sends no inference prompts.")
    parser.add_argument("--models-file", type=Path, default=DEFAULT_MODELS_PATH, help="Text file containing exactly three direct model IDs.")
    parser.add_argument("--runs", type=int, default=1, help="Independent runs per model/task (default: 1).")
    parser.add_argument("--max-tokens", type=int, default=384, help="Maximum output tokens per request (default: 384).")
    parser.add_argument("--delay", type=float, default=1.0, help="Delay between requests in seconds (default: 1).")
    args = parser.parse_args()

    if args.list_models:
        list_models(read_api_key())
        return
    if args.runs < 1 or args.runs > 3:
        raise SystemExit("--runs must be between 1 and 3 for this bounded pilot.")
    if args.max_tokens < 64 or args.max_tokens > 1024:
        raise SystemExit("--max-tokens must be between 64 and 1024.")
    if args.delay < 0 or args.delay > 30:
        raise SystemExit("--delay must be between 0 and 30 seconds.")
    models = load_models(args.models_file)
    run_experiment(models, args.runs, args.max_tokens, args.delay)


if __name__ == "__main__":
    main()
