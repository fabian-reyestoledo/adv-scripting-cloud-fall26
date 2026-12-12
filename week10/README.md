# Week 10 — Serverless EC2 Scheduler

Lambda functions that automatically start and stop EC2 instances tagged `env=dev` — cutting costs when compute isn't needed.

## What's inside

| File | Purpose |
|------|---------|
| `lambda_start_function.py` | Lambda handler that starts stopped `env=dev` instances |
| `lambda_stop_function.py` | Lambda handler that stops running `env=dev` instances |
| `lambda_start.py` / `lambda_stop.py` | Deployment helpers that package and upload the functions |
| `*.zip` | Packaged function bundles |
| `automateEC2.py` | Standalone stop-all script |
| `step5-*.jpg` / `step6-*.jpg` | CloudWatch screenshot evidence |

## Deploy

The `.zip` bundles can be uploaded directly to the Lambda console; attach CloudWatch Event/EventBridge rules to schedule them (e.g. stop at night, start in the morning).

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
