# 2027 — Infrastructure & Systems Engineering Marathon

[![Bilingual Engineering Log](https://img.shields.io/badge/Blog-EN%20%7C%20TR-0f766e?style=flat-square)](https://akgunmustafa.github.io/2027/)
[![Focus](https://img.shields.io/badge/Focus-Linux%20%7C%20Proxmox%20VE%20%7C%20Network%20%7C%20IaC%20%7C%20Security-1e293b?style=flat-square)](#four-flagship-projects)

> **EN:** A 52-week, execution-first systems engineering marathon by **Mustafa Akgün** focused on deep Linux administration, enterprise Proxmox VE virtualization, networking & firewalls, Infrastructure as Code (OpenTofu + Ansible), and production security — built in public with weekly bilingual (`EN / TR`) engineering logs.
>
> **TR:** **Mustafa Akgün** tarafından yürütülen 52 haftalık sistem ve altyapı mühendisliği maratonu: derin Linux yönetimi, kurumsal Proxmox VE sanallaştırma, ağ & firewall mimarisi, Kod Olarak Altyapı (OpenTofu + Ansible) ve canlı üretim güvenliği — haftalık çift dilli (`EN / TR`) teknik blog ve çalışan lab kodlarıyla.

---

## Live Engineering Blog / Teknik Blog

- **Web (`EN / TR`):** https://akgunmustafa.github.io/2027/
- **Operating Rules / Odak Anayasası:** [ANAYASA.md](ANAYASA.md)
- **53-Week Roadmap (`W00–W52`):** [roadmap/2027-master-plan.md](roadmap/2027-master-plan.md)
- **Exam-Grade Skill Checklist (`EX200 v10` & `EX294`):** [roadmap/sinav-kontrol-listesi.md](roadmap/sinav-kontrol-listesi.md)

---

## Four Flagship Projects / 4 Çeyrek Amiral Çıktısı

| Quarter | Window | Flagship Project | Focus Stack | Directory |
| :--- | :--- | :--- | :--- | :--- |
| **Q1** | `Jan 19 – Apr 04` | **Hardened Linux & Network Break-Fix Lab** | RHEL/Rocky 10 (`EX200 v10`), SELinux, LVM, `nftables`/`firewalld`, VLAN/Routing, `tcpdump` | [labs/q1-linux-network-breakfix](labs/q1-linux-network-breakfix/README.md) |
| **Q2** | `Apr 05 – Jul 04` | **Enterprise Proxmox VE HA & VMware Migration** | 3-Node Proxmox VE, Corosync HA, ZFS/Ceph, SDN, PBS, OVA/VMDK & ESXi Migration, DR | [labs/q2-proxmox-ha-migration](labs/q2-proxmox-ha-migration/README.md) |
| **Q3** | `Jul 05 – Oct 03` | **One-Command Datacenter (IaC & Observability)** | OpenTofu, Packer, Ansible (`ansible-navigator`/EE, `EX294`), FreeIPA, Prometheus/Grafana/Loki, CI/CD | [labs/q3-iac-datacenter-automation](labs/q3-iac-datacenter-automation/README.md) |
| **Q4** | `Oct 04 – Dec 31` | **Isolated Production Security Showcase** | Automated CIS Hardening, WireGuard Site-to-Site, Reverse Proxy TLS, Wazuh/SIEM, Rebuild-from-Zero DR | [labs/q4-prod-security-showcase](labs/q4-prod-security-showcase/README.md) |

---

## Operating Rhythm & Tooling

- **Daily (`10–15 min`):** Concise technical notes in `gunluk-til/YYYY-MM/` (`python3 araclar/hafta.py til`).
- **Weekly (`EN / TR`):** One deep engineering case study in `icerik/blog/` published automatically to GitHub Pages (`python3 site/build.py --base-url /2027 --out site/dist`).
- **Integrity Gate:** Every commit is verified by `python3 -m unittest discover -s tests -v` and `python3 araclar/hafta.py check`.

---

## OPSEC Principle

All architectures, scripts, diagrams, and troubleshooting runbooks in this repository are built from scratch in personal home-lab and isolated sandbox environments. Zero proprietary, confidential, or production employer data is ever committed here.
