# Q3 Flagship — One-Command Datacenter: IaC, Automation & Observability (`W27–W39`)

**Objective:** Automate the entire home-lab datacenter from template creation to centralized identity, monitoring, and CI-tested configuration management — covering **RHCE (`EX294`)** objectives through real production automation.

## Scope & Deliverables
- **Provisioning (`W27–W30`):** Packer + Cloud-Init golden images + **OpenTofu / Terraform** provisioning Proxmox VE VMs & networks declaratively.
- **Configuration Management (`W31–W34`):** **Ansible (`EX294`)** using **`ansible-navigator`**, **Execution Environments**, **`rhel-system-roles`**, reusable roles, Vault secrets, and **FreeIPA / LDAP** central authentication, SSH keys, and `sudo` policies.
- **Observability, CI/CD & Containers (`W35–W37`):** Prometheus + Grafana + Loki + Alertmanager, GitHub Actions Ansible lint/syntax/dry-run CI pipeline, and automated **Podman/Quadlets + Kubernetes** workload telemetry integration.
- **Verification (`W38–W39`):** Single-command rebuild demo (`labs/q3-iac-datacenter-automation/`) + timed `EX294` home-lab mock exam.

## Status
- [ ] `W30` OpenTofu + Cloud-Init + Packer provisioning pipeline working
- [ ] `W34` Ansible (`ansible-navigator`/EE) + FreeIPA fleet automation complete
- [ ] `W37` Monitoring stack + CI pipeline + container observability wired
- [ ] `W39` Flagship #3 published + timed `EX294` mock passed
