# 2027 Infrastructure Labs — Home Lab & Flagship Architecture

All labs in this repository are reproducible on a personal `x86_64` Ubuntu desktop running KVM/QEMU (`libvirt`) with nested virtualization enabled, plus a temporary isolated VPS during Q4.

## Hardware Scaling Policy (Calibrated in `W04`)

| Host RAM | Q1 Linux / Network Lab | Q2 Proxmox VE Cluster Topology | Q3 IaC & Observability |
| :--- | :--- | :--- | :--- |
| **`32 GB+`** | 3× Rocky/Alma + 1× Router/FW VM | 3-node nested Proxmox VE HA + Ceph + PBS | OpenTofu + Ansible/EE + FreeIPA + Prom/Grafana/Loki |
| **`16 GB`** | 2× Rocky/Alma + 1× Router/FW VM | 3-node lightweight Proxmox VE HA + ZFS/NFS shared storage + Alpine/Debian guests | OpenTofu + Ansible/EE + FreeIPA + lightweight metrics stack |
| **`<16 GB`** | 2× minimal Linux VMs | 2-node nested Proxmox VE + Corosync QDevice arbiter + NFS | Staged spin-up per module (IaC → FreeIPA → Monitoring) |

- **CPU Baseline Check (`W04`):** If host CPU supports `x86-64-v3` (AVX2), Q1/Q3 target **Rocky/Alma Linux 10 (`EX200 v10`)**. If not, fall back cleanly to **Rocky/Alma Linux 9** while keeping the identical automation and troubleshooting workflow.

## Flagship Directories
1. [Q1 — Hardened Linux & Network Break-Fix Lab](q1-linux-network-breakfix/README.md)
2. [Q2 — Enterprise Proxmox VE HA & VMware Migration](q2-proxmox-ha-migration/README.md)
3. [Q3 — One-Command Datacenter (IaC & Observability)](q3-iac-datacenter-automation/README.md)
4. [Q4 — Isolated Production Security Showcase](q4-prod-security-showcase/README.md)
