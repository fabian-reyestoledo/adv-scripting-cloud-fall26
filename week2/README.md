# Week 2 — AWS Credentials & First boto3 Call

Verify AWS access using STS (Security Token Service) and capture your account identity — the foundation for every later project.

## What's inside

| File | Purpose |
|------|---------|
| `hello.py` | Classic "Hello, World!" |
| `week1.py` | Uses boto3 STS `get_caller_identity()` and writes the account + user ID to `credential-check.txt` |
| `credential-check.txt` | Verified credential output |

## Run

```bash
uv sync
uv run python week1.py
```

Requires AWS CLI credentials configured on the machine.

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
