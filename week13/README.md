# Week 13 — Azure VM Provisioning

Provision a full Azure VM from pure Python using the official `azure-mgmt-*` SDKs — resource group, network, public IP, and compute.

## What's inside

| File | Purpose |
|------|---------|
| `provisionVM.py` | End-to-end VM provisioning (resource group → VNet → NIC → public IP → VM) |
| `requirements.txt` | Azure SDK dependencies |
| `step1-rg-list.jpg` | Resource group listing |
| `step2-vm.jpg` | Provisioned VM in the portal |
| `step3-api-ref.txt` | API/CLI reference notes |

## Run

```bash
uv sync
uv run python provisionVM.py
```

Requires `az login` (Azure CLI) for SDK authentication.

---
*Part of [adv-scripting-cloud-fall26](https://github.com/fabian-reyestoledo/adv-scripting-cloud-fall26) — see the top-level README for the full course map.*
