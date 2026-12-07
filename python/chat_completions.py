#!/usr/bin/env python3
"""Minimal OpenAI-compatible chat request against AihubMax (Python 3 stdlib only)."""

from __future__ import annotations

import json
import os
import sys
import urllib.request


API_BASE = "https://api.aihubmax.com/v1"


def main() -> int:
    api_key = os.environ.get("AIHUBMAX_API_KEY", "").strip()
    if not api_key:
        print("Set AIHUBMAX_API_KEY before running this script.", file=sys.stderr)
        return 1

    model = sys.argv[1] if len(sys.argv) > 1 else "gpt-6.2-sol"
    prompt = sys.argv[2] if len(sys.argv) > 2 else "Summarize unified multimodal APIs in two sentences."

    payload = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.4,
        },
        ensure_ascii=False,
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{API_BASE}/chat/completions",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    print(data["choices"][0]["message"]["content"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
