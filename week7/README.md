# Week 7 — S3 Website v2 & Error Handling

A cleaner, argument-driven S3 website builder with random bucket naming and proper `ClientError` handling.

## What's inside

| File | Purpose |
|------|---------|
| `s3_website_v1.py` | CLI-driven website builder (`argparse`) |
| `build_s3_website_v2.py` | v2: auto-generated bucket names, robust boto3 error handling |
| `delete_buckets.py` | Bulk deletes buckets for cleanup |
| `index.html` / `error.html` | Site content |
| `*-exception.jpg` | Screenshots of handled boto3 exceptions (bucket name, region, token) |

## Run

```bash
uv sync
uv run python build_s3_website_v2.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
