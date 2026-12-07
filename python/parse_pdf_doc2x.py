#!/usr/bin/env python3
"""Parse a complex multi-column PDF into Markdown via doc2x-v3 (Python 3 stdlib only).

Usage:
  export AIHUBMAX_API_KEY="sk-your-key-here"
  python parse_pdf_doc2x.py https://example.com/paper.pdf
"""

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
    if len(sys.argv) < 2:
        print("Usage: python parse_pdf_doc2x.py <PUBLIC_PDF_URL>", file=sys.stderr)
        print("Tip: For local PDFs, upload first via aihub-file-upload (see https://aihubmax.com/en/docs/api/media-and-upload).", file=sys.stderr)
        return 1

    pdf_url = sys.argv[1].strip()
    submitted = request_json(
        "POST",
        "/v3/task/submit",
        api_key,
        {
            "model": "doc2x-v3",
            "input": {
                "file_url": pdf_url,
                "output_format": "md",
            },
        },
    )
    task_id = submitted["task_id"]
    print(f"Submitted doc2x-v3 task_id={task_id}")

    for attempt in range(1, 49):
        result = request_json("GET", f"/v3/task/{task_id}", api_key)
        status = result.get("status")
        print(f"[{attempt}] status={status}")
        if status == "SUCCESS":
            print(json.dumps(result.get("data"), ensure_ascii=False, indent=2))
            return 0
        if status in ("FAILED", "FAILURE", "CANCELED"):
            print(json.dumps(result, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        time.sleep(5)

    print(f"Still running; continue polling GET /v3/task/{task_id}", file=sys.stderr)
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
