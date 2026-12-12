# Week 7 — Midterm: AWS Security Audit

Midterm project: three security-focused AWS auditing scripts covering IAM, security groups, and S3.

## What's inside

| File | Purpose |
|------|---------|
| `ec2-sg.py` | Converts EC2 security group inbound rules into a readable audit report |
| `iam-roles.py` | Flags IAM roles created within the last 90 days |
| `student-choice.py` | Audits S3 buckets for Block Public Access configuration |
| `*.jpg` | Output evidence for all three scripts |

## Run

```bash
uv sync
uv run python ec2-sg.py
uv run python iam-roles.py
uv run python student-choice.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
