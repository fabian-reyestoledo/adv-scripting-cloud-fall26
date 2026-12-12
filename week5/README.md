# Week 5 — EC2 Reporting

Inventory your EC2 estate with paginated `describe_instances` calls and export a clean CSV report.

## What's inside

| File | Purpose |
|------|---------|
| `ec2.py` | Instance provisioning helper module |
| `ec2_report.py` | Paginated EC2 inventory, optional filtering, CSV export |
| `export.csv` | Generated report |
| `step5-ec2_report_output.txt` | Console output of a full report run |

## Run

```bash
uv sync
uv run python ec2_report.py
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
