# Week 12 — Terraform Cloud + Lambda

Terraform-managed infrastructure with state in Terraform Cloud, paired with Lambda functions to stop EC2 instances.

## What's inside

| File | Purpose |
|------|---------|
| `main.tf` | AWS resources with a Terraform Cloud workspace (`freyestoledo-org` / `week12-mc-project`) |
| `startEC2/` | Module containing `main.tf` + `startEC2.py` Lambda code |
| `startEC2/startEC2.zip` | Packaged Lambda bundle |
| `stopEC2.py` / `stopEC2.zip` | Stop-EC2 Lambda code and bundle |
| `step2/3/4-*.jpg` | Lambda test results and Terraform Cloud output |

## Run

```bash
terraform init
terraform plan
terraform apply
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
