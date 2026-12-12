<div align="center">

# Advanced Scripting for Cloud Automation

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2%20%7C%20S3%20%7C%20Lambda%20%7C%20Terraform-FF9900?logo=amazon-aws&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-VM%20%7C%20Resource%20Groups-0078D4?logo=microsoft-azure&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-v1.x-7B42BC?logo=terraform&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

**Hands-on coursework exploring cloud automation with Python, boto3, AWS Lambda, Terraform, and Azure.**

</div>

---

## Overview

A semester-long, week-by-week exploration of cloud infrastructure and automation. Each weekly project builds on the previous ones, covering everything from bootstrapping an S3 static site to provisioning multi-module cloud environments in AWS and Azure.

The focus is on **infrastructure as code**, **serverless automation**, and **security hardening** — always automating with Python and splitting infrastructure definitions into reusable, version-controlled modules.

## Repository Structure

| Week | Topic | Highlights |
|------|-------|------------|
| `week1` | Python fundamentals | Scripting basics |
| `week2` | Environment setup | `uv`, project scaffolding |
| `week3` | S3 static websites | `build_s3_website.py` — automated site provisioning |
| `week4` | EC2 fundamentals | Instance provisioning with boto3 |
| `week5` | EC2 reporting | `ec2_report.py` — instance audits, CSV exports |
| `week6` | CloudWatch alarms | Alarm + email notifications for instance metrics |
| `week7` | S3 website v2 | Bucket management & site updates |
| `week7_midterm` | IAM & security groups | Midterm: IAM roles, SG auditing |
| `week8` | AWS Lambda | Serverless functions, triggers, testing |
| `week9` | Lambda monitoring | CloudWatch Logs integration |
| `week10` | EC2 automation | Lambda-powered start/stop scheduling |
| `week11` | Terraform (AWS) | First VPC + instance definitions as code |
| `week12` | Terraform + Lambda | `startEC2` automation modules |
| `week13` | Azure fundamentals | `provisionVM.py` — VM + resource groups |
| `week14` | Azure modules | `azure-vm` / `azure-vm-modules` IaC |
| `week15` | **EC2 security auditing** | 🔥 Terraform web VPC + Python security-group audit that revokes open SSH |

## Key Projects

- **EC2 Security Audit** (`week15/monitor_security.py`) — Audits every EC2 instance's security groups and automatically revokes SSH rules open to `0.0.0.0/0`, while preserving access from trusted IPs.
- **Serverless EC2 Scheduler** (`week10`) — Lambda functions that start and stop instances on a schedule to cut costs.
- **Multi-Cloud IaC** (`week11`–`week14`) — The same infrastructure modeled with Terraform for AWS and Azure, emphasizing reusable modules.
- **Automated S3 Websites** (`week3`, `week7`) — Create buckets, upload content, and configure static hosting entirely from a Python script.

## Tech Stack

| Layer | Tools |
|-------|-------|
| Languages | Python 3.14, Bash |
| AWS | EC2, S3, Lambda, CloudWatch, IAM, VPC |
| Azure | Virtual Machines, Resource Groups |
| IaC | Terraform (AWS + Azure modules) |
| Packaging | `uv`, `pyproject.toml` |

## Getting Started

Most projects are self-contained `uv` packages. From any week's directory:

```bash
uv sync          # install dependencies (per-week pyproject.toml)
uv run python <script.py>
```

Terraform projects (`week11`–`week15`) run with the standard workflow:

```bash
terraform init
terraform plan
terraform apply
```

> ⚠️ **Note:** All AWS/Azure resources require valid cloud credentials. State files, `.pem` keys, and `.env` files are deliberately excluded from the repository (see `.gitignore`).

## License

Distributed under the [MIT License](./LICENSE). See `LICENSE` for more information.

---

*Coursework repository — maintained by [Fabian Reyes Toledo](https://github.com/fabian-reyestoledo).*
