# Week 4 — EC2 Fundamentals

Create and terminate EC2 instances with boto3, using the latest Amazon Linux 2 AMI discovered automatically.

## What's inside

| File | Purpose |
|------|---------|
| `ec2.py` | `get_image()` resolves the newest Amazon Linux 2 AMI; creates/terminates instances with a `DRYRUN` safety flag |
| `ec2_script_output.txt` | Console output proving the instance was launched |

## Run

```bash
uv sync
uv run python ec2.py
```

> Set `DRYRUN = True` to test changes without actually creating instances.

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
