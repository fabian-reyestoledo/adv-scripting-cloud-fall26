# Week 9 — Lambda & CloudWatch Logs Monitoring

Hardening the week 8 tooling: S3 enforcement and CloudTrail scripts plus Lambda functions monitored through CloudWatch Logs.

## What's inside

| File | Purpose |
|------|---------|
| `s3enforce.py` | Create/delete S3 buckets (refined version) |
| `trail.py` | CloudTrail trail setup |
| `lambdaFunctionCode-1.jpg` / `lambdaFunctionCode-2.jpg` | Lambda function code |
| `cloudWatchLog.jpg` / `lambdaTestResult.jpg` | Log output and test results |
| `otherSecurityMonitoring.txt` | Notes on additional security monitoring |

## Run

```bash
uv sync
uv run python trail.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
