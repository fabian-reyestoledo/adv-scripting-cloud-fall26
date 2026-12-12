# Week 6 — CloudWatch Alarms & SNS Alerts

Let AWS respond to your infrastructure automatically: CloudWatch alarms watch CPU metrics and trigger SNS email notifications.

## What's inside

| File | Purpose |
|------|---------|
| `sns.py` | Creates an SNS topic and subscribes an email address |
| `stop_low_ec2.py` | Alarm that **stops** an instance when CPU utilization drops too low |
| `reboot_high_ec2.py` | Alarm that **reboots** an instance when CPU utilization runs too high |
| `ec2.py` | Instance provisioning helper |
| `email-high.jpg` / `email-low.jpg` / `alarm_history.jpg` | Proof: alert emails and alarm history |

## Run

```bash
uv sync
uv run python stop_low_ec2.py      # or reboot_high_ec2.py
```

> Confirm the email subscription in SNS before testing.

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
