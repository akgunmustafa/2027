# Q4 Flagship — Isolated Production Security Showcase (`W40–W46`)

**Objective:** Deploy a public, hardened production infrastructure showcase on a **dedicated, isolated temporary VPS** (`W40–W46` only) connected via WireGuard to a home-lab SIEM, proving automated CIS hardening, intrusion visibility, and measured rebuild-from-zero disaster recovery (`RTO` / `RPO`).

## Scope & Deliverables
- **Automated Hardening (`W40–W41`):** Ansible-driven **CIS Benchmark** Linux hardening, SSH/PAM lockdown, kernel `sysctl` tuning, `auditd` rules, automated TLS reverse proxy.
- **Hybrid Site-to-Site Security Telemetry (`W42–W43`):** Encrypted **WireGuard** tunnel forwarding isolated VPS security logs & metrics to home-lab **Wazuh / SIEM** + alerting rules (`CrowdSec`/`fail2ban` + log correlation).
- **Disaster Recovery Drill (`W44`):** Controlled **rebuild-from-zero** simulation with recorded `RTO` and `RPO` measurements from encrypted backups + IaC redeploy.
- **Flagship Release (`W45–W46`):** Sanitized architecture diagram, Ansible hardening roles, security posture checklist, and public DR drill report.

## Status
- [ ] `W41` Isolated VPS provisioned & CIS-hardened via Ansible
- [ ] `W43` WireGuard → home-lab Wazuh/SIEM alerting live
- [ ] `W44` Rebuild-from-zero DR drill timed (`RTO`/`RPO` documented)
- [ ] `W46` Flagship #4 published with EN/TR security case study
