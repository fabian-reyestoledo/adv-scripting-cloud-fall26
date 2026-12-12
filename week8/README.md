# Week 8 — AWS Lambda & CloudTrail

Serverless introduction: reusable S3 tooling plus a CloudTrail trail for auditing API activity.

## What's inside

| File | Purpose |
|------|---------|
| `s3enforce.py` | CLI to create or delete S3 buckets with boto3 |
| `trail.py` | Creates a CloudTrail trail and attaches it to a bucket |
| `automateLambda.txt` | Written walkthrough of the Lambda setup |
| `lambdaCode.jpg` / `lambdaTestResult.jpg` / `lambdaTriggerMetrics.jpg` | Deployment evidence |

## Run

```bash
uv sync
uv run python trail.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
