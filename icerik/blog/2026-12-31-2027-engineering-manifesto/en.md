---
title: 2027 Engineering Manifesto: From Scattered Side Apps to Deep Infrastructure
date: 2026-12-31
week: W00
quarter: Q0
tags: linux, proxmox, systems-engineering, career
summary: Why I am saying NO to scattered AI side apps and committing 52 weeks to deep Linux, Proxmox VE, networking, IaC automation, and production security.
status: published
---

Generative AI has pushed the marginal cost of writing basic CRUD software close to zero. Spinning up another small web app is no longer a technical moat — it is purely a distribution and marketing game. Meanwhile, **deep infrastructure engineering** — resilient Linux fleets, post-Broadcom Proxmox VE clusters, clean VLAN/firewall architectures, and reproducible automation — is more valuable than ever.

## What Is Fading vs. What Is Compounding

Manual, click-driven system administration is rapidly being automated away. Yet three pillars remain stubbornly hard and high-leverage:

1. **Architectural Accountability:** No serious organization hands over production firewall policy, storage quorum decisions, or disaster recovery sign-off to an unsupervised agent.
2. **Complex Live-System Debugging:** Split-brain clusters, asymmetric routing, MTU black holes, and SELinux/storage interactions demand real mental models — not plausible-sounding guesses.
3. **Infrastructure-as-Code Leverage:** An engineer who combines Linux depth with OpenTofu and Ansible delivers repeatable, auditable fleet operations at scale.

## Four Flagship Outputs for 2027

Rather than chasing four domains randomly every week, 2027 follows one sequential backbone per quarter, producing **4 reproducible public infrastructure labs**:

| Quarter | Focus | Flagship Deliverable |
| :--- | :--- | :--- |
| **Q1** | Linux (`EX200 v10`) & Networking/Firewall | 15 real-world Linux & network Break-Fix lab scenarios |
| **Q2** | Enterprise Proxmox VE & Migration | Nested 3-node HA, ZFS/Ceph, SDN, PBS, and VMware-to-Proxmox migration runbook |
| **Q3** | One-Command Datacenter | OpenTofu, Packer, Ansible (`EX294`), FreeIPA, Prometheus/Grafana/Loki, CI/CD |
| **Q4** | Isolated Production Security | Automated CIS hardening, WireGuard → home-lab SIEM, and timed rebuild-from-zero DR |

## The Rule of Execution

> Most people do not fail for lack of a better plan; they fail because they abandon their plan when the next shiny idea arrives.

Instead of unsustainable bursts, this marathon runs on an unbreakable floor: `1.5–2 hours` on weekdays, `3–4 hours` on weekends, concise daily technical notes (`gunluk-til/`), and one bilingual (`EN / TR`) engineering article per week. Every off-roadmap distraction gets the same answer: **NO — parked for 2028.**
