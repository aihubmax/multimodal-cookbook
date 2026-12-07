#!/usr/bin/env python3
"""Submit and poll a unified async multimodal task on AihubMax (Python 3 stdlib only)."""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.request


API_ORIGIN = "https://api.aihubmax.com"


def request_json(method: str, path: str, api_key: str, body: dict | None = None) -> dict:
    raw = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
    headers = {"Authorization": f"Bearer {api_key}"}
    if raw is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{API_ORIGIN}{path}", data=raw, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    api_key = os.environ.get("AIHUBMAX_API_KEY", "").strip()
    if not api_key:
        print("Set AIHUBMAX_API_KEY before running this script.", file=sys.stderr)
        return 1

    submit_body = {
        "model": "suno/music",
        "input": {
            "mv": "chirp-v6",
            "custom": False,
            "gpt_description_prompt": "warm acoustic guitar, peaceful morning coffee shop",
        },
    }
    submitted = request_json("POST", "/v3/task/submit", api_key, submit_body)
    task_id = submitted["task_id"]
    print(f"Submitted task_id={task_id}")

    # Poll the same task_id until terminal status (never re-submit on timeout)
    for attempt in range(1, 37):
        result = request_json("GET", f"/v3/task/{task_id}", api_key)
        status = result.get("status")
        print(f"[{attempt}] status={status}")
        if status == "SUCCESS":
            print("Task succeeded. Download output URLs within 24 hours:")
            print(json.dumps(result.get("data"), ensure_ascii=False, indent=2))
            return 0
        if status in ("FAILED", "FAILURE", "CANCELED"):
            print(json.dumps(result, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        time.sleep(5)

    print(f"Still running after polling window; resume later with GET /v3/task/{task_id}", file=sys.stderr)
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
