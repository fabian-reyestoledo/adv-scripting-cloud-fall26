# Week 14 — Azure Infrastructure as Code

Azure deployments modeled with Terraform — both a single-resource config and a **modular** version with a reusable `website` module.

## What's inside

| Path | Purpose |
|------|---------|
| `azure-vm/` | Single-module Terraform config (VM + variables) |
| `azure-vm-modules/` | Modular config using `modules/website` for reusable VM deployments |
| `azure-vm-modules/modules/website/` | Reusable module (has its own README) |
| `step2-*.jpg` / `step3-*.jpg` | VM IP, SSH, and DNS evidence |
| `step4-website.jpg` | Hosted website result |
| `step5-*.tf` | Reference fragments (database, load balancer, secrets) |

## Run

```bash
cd azure-vm-modules
terraform init
terraform plan
terraform apply
```

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
