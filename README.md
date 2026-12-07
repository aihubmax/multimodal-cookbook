## AihubMax Multimodal API Cookbook

Zero-dependency Python and cURL client recipes for calling **AihubMax** across synchronous LLM endpoints (`/v1`) and unified asynchronous multimodal endpoints (`/v3/task/*`).

- **Model Plaza & Pricing**: [aihubmax.com/en/models/](https://aihubmax.com/en/models/) ([中文](https://aihubmax.com/models/))
- **5-Minute Quickstart**: [aihubmax.com/en/docs/quickstart](https://aihubmax.com/en/docs/quickstart)
- **Unified Async Task API Spec**: [aihubmax.com/en/docs/api/v3-async-task](https://aihubmax.com/en/docs/api/v3-async-task)
- **Remote MCP Integration**: [aihubmax/aihubmax-mcp](https://github.com/aihubmax/aihubmax-mcp)

### Prerequisites

1. Create an API key in [AihubMax API Keys](https://api.aihubmax.com/keys) with access to the token group required by your target model.
2. Export your key as an environment variable (never commit real keys to source control):

```bash
export AIHUBMAX_API_KEY="sk-your-key-here"
```

### Recipes

| Script | Protocol | What It Demonstrates |
| --- | --- | --- |
| [`python/chat_completions.py`](python/chat_completions.py) | `POST /v1/chat/completions` | OpenAI-compatible synchronous chat request using Python stdlib (`urllib.request`) |
| [`python/async_multimodal_task.py`](python/async_multimodal_task.py) | `POST /v3/task/submit` + `GET /v3/task/{task_id}` | Submit and poll an async multimodal job (example: `suno/music`) with bounded polling |
| [`python/parse_pdf_doc2x.py`](python/parse_pdf_doc2x.py) | `aihub-file-upload` + `POST /v3/task/submit` | Upload a local PDF (up to 50 MiB) or pass a public PDF URL to `doc2x-v3` for Markdown / LaTeX / DOCX conversion |

### Quick cURL Reference

```bash
# Synchronous chat completion
curl -X POST "https://api.aihubmax.com/v1/chat/completions" \
  -H "Authorization: Bearer $AIHUBMAX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-6.2-sol","messages":[{"role":"user","content":"Hello AihubMax!"}]}'

# Unified async multimodal task submit
curl -X POST "https://api.aihubmax.com/v3/task/submit" \
  -H "Authorization: Bearer $AIHUBMAX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"suno/music","input":{"mv":"chirp-v6","custom":false,"gpt_description_prompt":"warm acoustic guitar morning coffee"}}'
```

> All generated media and document output URLs expire after **24 hours**. Download finished files to your own storage once `status == "SUCCESS"`.
