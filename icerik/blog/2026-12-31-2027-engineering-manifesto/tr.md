---
title: 2027 Mühendislik Manifestosu: Yan Uygulamalardan Derin Altyapıya
date: 2026-12-31
week: W00
quarter: Q0
tags: linux, proxmox, systems-engineering, career
summary: Yapay zekâ çağında neden dağınık yan uygulamalara HAYIR deyip 52 hafta boyunca derin Linux, Proxmox VE, ağ/firewall, IaC ve üretim güvenliğine odaklanıyorum?
status: published
---

Yapay zekâ yazılım üretme maliyetini dramatik biçimde düşürdü. Bugün temel bir CRUD uygulamasını birkaç saatte üretmek artık mühendislik avantajı değil; tamamen dağıtım ve pazarlama yarışı. Buna karşılık **gerçek altyapı mühendisliği** — dayanıklı Linux sunucu filoları, Broadcom sonrası kurumsal Proxmox VE kümeleri, katmanlı firewall/VLAN mimarileri ve tekrarlanabilir otomasyon — hiç olmadığı kadar kritik.

## Klasik Sysadmin Ölürken Ne Değerleniyor?

Arayüzden manuel sanal makine açan, tekrarlı işleri elle yapan klasik sistem yöneticiliği hızla otomasyona ve yapay zekâya devrediliyor. Ancak üç alan kolay kolay devredilemez:

1. **Mimari Sorumluluk:** Kritik veri merkezinde bir depolama kümesinin, güvenlik duvarı politikasının veya çekirdek güncellemesinin son sorumluluğu insanda kalır.
2. **Karmaşık Canlı Arızalar:** Split-brain olmuş bir küme, MTU/VLAN kaynaklı gizli paket kaybı veya SELinux/storage etkileşimi bağlam dışı tahminle değil, derin sistem bilgisiyle çözülür.
3. **Kod Olarak Altyapı (IaC) Kaldıracı:** OpenTofu ve Ansible ile onlarca sunucuyu hatasız ve denetlenebilir yöneten mühendis, tek başına bir ekibin verimini üretir.

## 2027'nin 4 Amiral Çıktısı

Bu yıl boyunca her çeyrekte tek bir ana omurgaya odaklanıp çalışan, kamuya açık **4 amiral altyapı labı** inşa edeceğim:

| Çeyrek | Odak | Amiral Çıktı |
| :--- | :--- | :--- |
| **Q1** | Linux (`EX200 v10`) & Ağ/Firewall | 15 gerçek arıza senaryolu Break-Fix Lab Paketi |
| **Q2** | Kurumsal Proxmox VE & Göç | 3-node HA, ZFS/Ceph, SDN, PBS ve VMware→Proxmox göç runbook'u |
| **Q3** | Tek Komutla Veri Merkezi | OpenTofu, Packer, Ansible (`EX294`), FreeIPA, Prometheus/Grafana/Loki, CI/CD |
| **Q4** | İzole Üretim Güvenliği | Otomatik CIS Hardening, WireGuard → Ev SIEM ve sıfırdan yık-kur DR tatbikatı |

## Plana Sadakat Kuralı

> İnsanların başaramadığı şey daha iyi bir plan bulmak değil, seçtiği tek plana 52 hafta sadık kalmaktır.

2027 boyunca yüksek motivasyon patlamaları yerine kırılmaz bir taban ritimle ilerliyorum: hafta içi `1.5–2 saat`, hafta sonu `3–4 saat`, her gün kısa bir teknik not (`gunluk-til/`) ve her hafta çift dilli (`EN / TR`) bir mühendislik yazısı. Odak dışındaki her yeni fikrin cevabı şimdiden belli: **HAYIR — 2028'e park.**
