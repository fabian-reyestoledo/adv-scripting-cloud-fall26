# Week 15 — EC2 Security Group Audit

Automates the detection and remediation of misconfigured AWS security groups.

## What it does

- **Provisions test infrastructure** (`ec2_create_for_testing.py`) — creates EC2 instances with intentionally open security groups so the audit has something to find.
- **Audits security groups** (`monitor_security.py`) — scans every EC2 instance's security groups for SSH (port 22) open to `0.0.0.0/0`.
- **Remediates automatically** — revokes open SSH ingress rules while preserving access from specific trusted IPs.

```
EC2 instances ──▶ enumerate security groups ──▶ SSH open to 0.0.0.0/0? ──▶ revoke rule
```

## Infrastructure (Terraform)

`terraform-web/` provisions a VPC with public/private subnets, an ALB, and EC2 instances configured with an `init-script.sh` that boots Apache.

## Setup

```bash
uv sync                         # install boto3
uv run python ec2_create_for_testing.py   # spin up test instances
uv run python monitor_security.py          # audit + fix security groups
```

> Requires AWS credentials with EC2 permissions. Secrets and `.tfstate` files are excluded from git.
