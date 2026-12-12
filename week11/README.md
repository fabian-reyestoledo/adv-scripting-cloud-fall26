# Week 11 — Terraform on AWS

First infrastructure-as-code: a single EC2 instance defined entirely in Terraform.

## What's inside

| File | Purpose |
|------|---------|
| `main.tf` | Provider config + `aws_instance` resource (t2.micro, key pair) |
| `variables.tf` | Input variables (region, AMI, instance type) |
| `outputs.tf` | Public IP/SSH connection info |
| `step7-*.jpg` | SSH access evidence |

## Run

```bash
terraform init
terraform plan
terraform apply
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
