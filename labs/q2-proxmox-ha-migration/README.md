# Q2 Flagship — Enterprise Proxmox VE HA & VMware Migration (`W14–W26`)

**Objective:** Design, break, recover, and document an enterprise-grade **Proxmox VE** cluster architecture built for post-Broadcom VMware migrations under a `$0` licensing budget.

## Scope & Deliverables
- **Cluster & HA (`W16–W17`):** Multi-node nested Proxmox VE cluster on Ubuntu KVM (sized per `labs/README.md`), Corosync ring design, quorum/QDevice, HA groups, fencing/node-failure drills.
- **Storage & SDN (`W18–W19`):** ZFS replication & Ceph (or ZFS/NFS per host RAM), Proxmox SDN (VLAN/VXLAN zones), cluster & guest firewall rules.
- **Backup & VMware → Proxmox Migration (`W20–W21`):**
  - Proxmox Backup Server (PBS) incremental backups, deduplication, verify/prune schedules, bare-metal restore drill.
  - **Primary `$0` Migration Path:** Offline **OVA/OVF + VMDK** migration (`qm importovf`, `qemu-img convert`, VirtIO drivers, NIC/MAC & `fstab` remediation).
  - **Bonus Path (if host RAM permits):** Live free **ESXi 8.0U3e** nested host → Proxmox VE **ESXi Import Wizard** workflow.
- **Flagship Release (`W24–W26`):** End-to-end architecture diagram, migration checklist, and live node-pull DR failover report.

## Status
- [ ] `W17` Proxmox VE HA cluster & Corosync quorum operational
- [ ] `W19` Storage (ZFS/Ceph) & Proxmox SDN validated
- [ ] `W21` PBS backup/restore & VMware→Proxmox migration runbook verified
- [ ] `W26` Flagship #2 published with EN/TR case study series
