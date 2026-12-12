# Week 3 — S3 Static Website

Fully automated S3 static website hosting: create the bucket, upload pages, and enable public website hosting — all from Python.

## What's inside

| File | Purpose |
|------|---------|
| `build_s3_website.py` | Creates the bucket, configures public access, uploads `index.html` / `error.html`, enables static hosting |
| `listbuckets.py` | Lists all S3 buckets and their object counts |
| `index.html` / `error.html` | Static site content |
| `output_website.txt` | Endpoint URL printed by the build script |
| `webpage.jpg` | Screenshot of the live site |

## Run

```bash
uv sync
uv run python build_s3_website.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
