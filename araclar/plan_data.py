#!/usr/bin/env python3
"""
2027 Maratonu — 53 Haftalık (W00-W52) Tek Doğruluk Kaynağı ve Markdown Üreteci.
Sıfır harici bağımlılık; Python 3.10+ standart kütüphanesi ile çalışır.
"""
from __future__ import annotations

import argparse
import datetime as dt
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class WeekSpec:
    code: str
    quarter: str
    start_date: dt.date
    end_date: dt.date
    mode: str
    title: str
    tech_focus: str
    deliverable: str
    blog_topic: str
    exam_refs: tuple[str, ...]
    linkedin_quota: int


def _week_dates(index: int) -> tuple[dt.date, dt.date]:
    if index == 0:
        return dt.date(2026, 12, 30), dt.date(2027, 1, 3)
    if 1 <= index <= 51:
        start = dt.date(2027, 1, 4) + dt.timedelta(days=7 * (index - 1))
        return start, start + dt.timedelta(days=6)
    if index == 52:
        return dt.date(2027, 12, 27), dt.date(2027, 12, 31)
    raise ValueError(f"Invalid week index: {index}")


_RAW_SPECS: tuple[tuple[int, str, str, str, str, str, str, tuple[str, ...], int], ...] = (
    # Q0 — Faz 0: Akademik Koruma & Maraton Kurulumu (30 Ara 2026 - 17 Oca 2027)
    (0, "Q0", "FINAL-HAZIRLIK", "Maraton Açılışı & Akademik Koruma Başlangıcı",
     "2027 repo/blog/OPSEC altyapısı ve Güz finalleri yoğun teorik hazırlık (sıfır yeni lab)",
     "2027 public vitrin, EN/TR statik blog ve ilk TIL kaydı canlı",
     "2027 Mühendislik Manifestosu: Yan Uygulamalardan Derin Altyapıya", (), 1),
    (1, "Q0", "FINAL-HAZIRLIK", "Akademik Koruma — Yoğun Sınav Hazırlığı",
     "İşletim sistemleri, otomata ve yazılım mühendisliği yoğun soru çözümü (minimum teknik bakım)",
     "Günlük 10 dk TIL zinciri korunarak sınav hazırlık bloklarının tamamlanması",
     "Kısa Not: İşletim Sistemleri Teorisi ile Gerçek Linux Çekirdeği Arasındaki Köprü", (), 1),
    (2, "Q0", "FINAL-SINAV", "Akademik Koruma — Güz Final Haftası",
     "Sınav haftası tam odak; teknik tarafta yalnızca 10 dk minimum canlılık",
     "İlk 4 finalin tamamlanması ve hafta sonu ağ/etkileşim son tekrarı",
     "Yayın Yok (Sınav Haftası Koruma — Kısa LinkedIn Güncellemesi)", (), 1),

    # Q1 — Linux (EX200 v10 Tam Kapsam) & Ağ/Firewall + Sektör Kalibrasyonu (18 Oca - 04 Nis)
    (3, "Q1", "GECIS", "Q1 Başlangıcı: Sektör Beceri Kalibrasyonu & Lab Planı",
     "18 Oca son sınavlar biter; 19 Oca itibarıyla 2027 kurumsal altyapı beceri haritası kalibrasyonu ve ev PC donanım envanteri",
     "Güncellenmiş Q1–Q4 teknik öncelik matrisi + labs/README.md donanım/CPU (x86-64-v3) profili",
     "2027 Sistem Mühendisliği Yetkinlik Haritası: Sektör Gerçekte Neye Yatırım Yapıyor?", (), 2),
    (4, "Q1", "TAM-GAZ", "Ubuntu KVM/libvirt Lab Kurulumu & Temel Linux Araçları",
     "Ev masaüstü PC'de Ubuntu + KVM/QEMU/libvirt nested sanallaştırma, Rocky/Alma 10 (fallback 9) VM'leri, I/O, grep/regex, tar, SSH anahtar yönetimi",
     "3 VM'li temel KVM lab ağı + otomatik VM kurulum notları",
     "Ev Bilgisayarıyla Tekrarlanabilir Linux KVM/libvirt Labı Nasıl Kurulur?", ("EX200-Essential",), 2),
    (5, "Q1", "TAM-GAZ", "Boot Süreci, GRUB, Systemd Servisleri & Timers",
     "GRUB2/initramfs arıza kurtarma, root parola kurtarma, systemd unit/target yönetimi, systemd timers (cron alternatifi), tuned profilleri",
     "Break-Fix Senaryoları #1–#3 (bozuk GRUB, hatalı fstab, takılan systemd servisi)",
     "Linux Açılmadığında Panik Yok: GRUB, initramfs ve systemd Kurtarma Rehberi", ("EX200-Operate", "EX200-Timers"), 2),
    (6, "Q1", "TAM-GAZ", "LVM, XFS/ext4 Depolama, fstab & autofs",
     "Parted/fdisk, PV/VG/LV oluşturma ve canlı boyutlandırma, XFS/ext4, UUID/LABEL kalıcı bağlama, NFS + autofs isteğe bağlı bağlama",
     "Break-Fix Senaryoları #4–#6 (dolu LV genişletme, bozuk fstab, autofs haritalama)",
     "Canlı Linux Sunucuda Kesintisiz LVM ve autofs Yönetimi", ("EX200-Storage", "EX200-Filesystems"), 2),
    (7, "Q1", "OKUL+MARATON", "DNF5, Flatpak, Kullanıcı/Sudo & Bash Otomasyonu",
     "Bahar dönemi başlar (günlük 20–30 dk okul koruma aktif). DNF5 depo yönetimi, Flatpak remote/uygulama, kullanıcı/grup/chage politikaları, sağlam Bash betikleri",
     "Break-Fix #7–#8 + üretim tarzı Bash sunucu sağlık/denetim betiği",
     "RHEL 10 ile Gelen DNF5, systemd Timers ve Hataya Dayanıklı Bash Betikleri", ("EX200-Deploy", "EX200-Scripting", "EX200-Users"), 2),
    (8, "Q1", "OKUL+MARATON", "SELinux Derinlik, Journald/Rsyslog & Performans Analizi",
     "SELinux enforcing modunda kontekst/port/boolean hata ayıklama (semanage, restorecon, ausearch/audit2why), kalıcı journald, chrony NTP, ss/iostat/vmstat darboğaz analizi",
     "Break-Fix #9–#10 (SELinux erişim reddi çözümü + I/O-CPU darboğaz raporu)",
     "SELinux'u Kapatmak Çözüm Değil: 10 Dakikada Enforcing Hata Ayıklama", ("EX200-Security", "EX200-Operate"), 2),
    (9, "Q1", "OKUL+MARATON", "Linux Ağ Yığını: nmcli, Bridge, 802.1Q VLAN & LACP Bonding",
     "NetworkManager (nmcli), Linux bridge, 802.1Q VLAN tagging, LACP (802.3ad) bonding/teaming, policy routing ve iproute2",
     "Çok VLAN'lı Linux router/bridge topolojisi + Break-Fix #11–#12",
     "Sunucu Tarafında VLAN, Linux Bridge ve LACP Bonding Mimarisi", ("EX200-Network",), 2),
    (10, "Q1", "OKUL+MARATON", "Firewalld & nftables Politika Mimarisi",
     "firewalld zone/rich-rule/port-forwarding + alttaki nftables tablo/zincir/set anatomisi, stateful NAT/MASQUERADE ve varsayılan-red (default-deny) tasarımı",
     "Çok bölgeli Linux firewall kuralları + Break-Fix #13",
     "firewalld'nin Altında Ne Var? Üretim Odaklı nftables Güvenlik Tasarımı", ("EX200-Security",), 2),
    (11, "Q1", "OKUL+MARATON", "Paket Analizi (tcpdump/tshark), DNS/DHCP & Ağ Arıza Avı",
     "tcpdump BPF filtreleri, TCP el sıkışma/MTU/MSS sorunları, asimetrik routing, unbound/bind DNS ve DHCP hata ayıklama",
     "Break-Fix #14–#15 (MTU kara deliği ve DNS/firewall kaynaklı paket kaybı)",
     "Sorun Ağda mı Sunucuda mı? tcpdump ile Gerçek Paket Analizi Senaryoları", ("EX200-Network",), 2),
    (12, "Q1", "OKUL+MARATON", "Q1 Amiral Çıktı #1 Paketleme — 15 Break-Fix Labı",
     "15 Break-Fix senaryosunun tek komutla boz/doğrula betiklerine bağlanması, diyagramlar ve eksiksiz runbook dokümantasyonu",
     "labs/q1-linux-network-breakfix/ eksiksiz ve doğrulanabilir sürüm",
     "15 Gerçek Linux & Ağ Arıza Senaryosu: Açık Kaynak Break-Fix Lab Paketi", ("EX200-All",), 3),
    (13, "Q1", "OKUL+MARATON", "3 Saatlik Zamanlı EX200 v10 Mock Sınavı & Q1 Kapanış",
     "Kendi labında internetsiz 3 saatlik tam RHCSA EX200 v10 simülasyonu, reboot doğrulaması, eksik kapatma ve Q1 portföy güncellemesi",
     "EX200 v10 kontrol listesi %100 işaretli + Q1 bilanço raporu",
     "Sıfır Bütçeyle RHCSA (EX200 v10) Seviyesini Ev Labında Nasıl Test Ettim?", ("EX200-Mock",), 3),

    # Q2 — Kurumsal Proxmox VE & VMware Göç Mimarisi + Mezuniyet (05 Nis - 04 Tem)
    (14, "Q2", "VIZE-KORUMA", "Akademik Koruma — Bahar Ara Sınav Hazırlığı",
     "10 Nis ara sınav başlangıcı; teknik tarafta yalnızca 10 dk TIL + Proxmox mimari ön okuma",
     "Vize çalışma takvimi yürütülür; zincir bozulmaz",
     "Kısa Not: Broadcom Sonrası Kurumsal Sanallaştırma Mimarisine Geçiş Notları", (), 1),
    (15, "Q2", "VIZE-KORUMA", "Akademik Koruma — Bahar Ara Sınav Haftası",
     "10–18 Nis ara sınavları tam odak; teknik tempo minimum canlılık modunda",
     "Tüm Bahar ara sınavlarının tamamlanması",
     "Yayın Yok (Ara Sınav Koruma — Kısa LinkedIn Güncellemesi)", (), 1),
    (16, "Q2", "OKUL+MARATON", "Nested Proxmox VE Küme Kurulumu & Corosync Mimarisi",
     "Ev PC'de donanım profiline göre 3-node (veya 2-node+QDevice) Proxmox VE kümesi, ayrı Corosync ağı, pmxcfs (/etc/pve) anatomisi",
     "Çalışan çok düğümlü Proxmox VE kümesi + ağ/quorum diyagramı",
     "Tek Masaüstü PC Üzerinde 3 Düğümlü Nested Proxmox VE Kümesi Kurmak", (), 2),
    (17, "Q2", "OKUL+MARATON", "Yüksek Erişilebilirlik (HA), Quorum & Split-Brain Tatbikatı",
     "Proxmox HA Manager, Watchdog/Fencing davranışı, HA grupları, canlı düğüm fişini çekme ve quorum kurtarma senaryosu",
     "Belgelenmiş canlı node-failover ve split-brain önleme testi",
     "Proxmox HA Gerçekten Nasıl Çalışır? Quorum, Fencing ve Split-Brain Testi", (), 2),
    (18, "Q2", "OKUL+MARATON", "Depolama Mimarisi: ZFS Replikasyonu & Ceph (Ölçekli)",
     "ZFS pool/dataset/snapshot/send-recv replikasyonu + RAM profiline göre Ceph (OSD/MON/MGR/PG) veya paylaşımlı ZFS/NFS performans ölçümü (fio)",
     "Storage karşılaştırma raporu + ZFS/Ceph arızalı disk kurtarma runbook'u",
     "Proxmox İçin Depolama Seçimi: ZFS Replikasyon vs. Ceph Kümesi", (), 2),
    (19, "Q2", "OKUL+MARATON", "Proxmox SDN (VLAN / VXLAN) & Küme Güvenlik Duvarı",
     "Proxmox SDN Zone/VNet tasarımı, izole kiracı ağları, datacenter/host/VM katmanında Proxmox Firewall ve güvenlik grupları",
     "Çok katmanlı (DMZ/App/DB) izole SDN + firewall lab topolojisi",
     "Proxmox SDN ve Çok Katmanlı Güvenlik Duvarı ile Ağ Segmentasyonu", (), 2),
    (20, "Q2", "OKUL+MARATON", "Proxmox Backup Server (PBS) & Yedekleme Mühendisliği",
     "PBS kurulumu, istemci-tarafı şifreleme, chunk deduplication, verify/prune/GC zamanlamaları ve sıfırdan çıplak geri yükleme testi",
     "Doğrulanmış PBS yedekleme politikası ve geri yükleme süre raporu",
     "Test Edilmeyen Yedek Yedek Değildir: Proxmox Backup Server (PBS) Mimarisi", (), 2),
    (21, "Q2", "OKUL+MARATON", "VMware → Proxmox VE Göç Laboratuvarı (OVA/VMDK & ESXi)",
     "Garantili $0 ana yol: OVA/OVF + VMDK göçü (qm importovf, qemu-img, VirtIO sürücü/NIC/fstab uyarlama) + RAM yeterliyse ücretsiz ESXi 8.0U3e Import Wizard",
     "Tekrarlanabilir VMware→Proxmox göç kontrol listesi ve test raporu",
     "Broadcom Sonrası VMware'den Proxmox VE'ye Sorunsuz Göç Rehberi", (), 3),
    (22, "Q2", "FINAL-KORUMA", "Akademik Koruma — Bahar Final Başlangıcı",
     "03 Haz Bahar finalleri başlar; teknik tarafta yalnızca 10 dk TIL minimum canlılık",
     "Mezuniyet final sınavlarına tam odak",
     "Yayın Yok (Final Haftası Koruma — Kısa LinkedIn Güncellemesi)", (), 1),
    (23, "Q2", "FINAL-KORUMA", "Akademik Koruma — Bahar Finalleri & MEZUNİYET",
     "03–13 Haz dönem sonu sınavları ve Bilgisayar Mühendisliği mezuniyet kapanışı",
     "Tüm derslerin tamamlanması ve diploma kırmızı çizgisinin geçilmesi",
     "Yayın Yok (Mezuniyet Haftası — Kısa Kutlama & Q2 Devam Güncellemesi)", (), 1),
    (24, "Q2", "AMIRAL-KAPAT", "Canlı Felaket Kurtarma (DR) Tatbikatı",
     "Mezuniyet sonrası tam özgürlük: düğüm kaybı + disk bozulması + PBS'den tam geri yükleme uçtan uca DR tatbikatı",
     "Ölçülmüş RTO/RPO değerleriyle DR tatbikat raporu",
     "Proxmox Kümesinde Kasıtlı Arıza: Canlı Düğüm Kaybı ve PBS Kurtarma Testi", (), 2),
    (25, "Q2", "AMIRAL-KAPAT", "Q2 Amiral Çıktı #2 Paketleme & Mimari Dokümantasyon",
     "labs/q2-proxmox-ha-migration/ reposunun diyagramlar, yapılandırma örnekleri ve göç runbook'larıyla cilalanması",
     "Tamamlanmış, yeniden üretilebilir Q2 Amiral Projesi",
     "Kurumsal Proxmox VE Mimarisi: Küme, Depolama, SDN ve Göç Vaka Analizi", (), 3),
    (26, "Q2", "AMIRAL-KAPAT", "Yarı Yıl Bilançosu & Q3 IaC Hazırlığı",
     "İlk 6 ay teknik değerlendirmesi, mezuniyet sonrası portföy güncellemesi, LinkedIn yarı yıl proje vitrini ve Q3 araç zinciri hazırlığı",
     "Güncel 2027 portföy özeti + yarı yıl maraton raporu",
     "2027 İlk 6 Ay Bilançosu: Mezuniyet, Linux Temeli ve Proxmox HA Labı", (), 3),

    # Q3 — Tek Komutla Veri Merkezi: IaC, EX294 Otomasyon & Gözlemlenebilirlik (05 Tem - 03 Eki)
    (27, "Q3", "TAM-GAZ", "Cloud-Init & Packer ile Altın VM Şablonları",
     "Proxmox VE üzerinde Cloud-Init imaj hazırlığı ve Packer ile tekrarlanabilir sertleştirilmiş Rocky/Ubuntu golden template üretimi",
     "Otomatik golden template Packer/Cloud-Init kodu",
     "Manuel ISO Kurulumunu Bırakın: Proxmox + Packer + Cloud-Init Altın İmajlar", (), 2),
    (28, "Q3", "TAM-GAZ", "OpenTofu / Terraform ile Proxmox Altyapı Kodlaması",
     "OpenTofu bpg/proxmox sağlayıcısı, modüler VM/ağ tanımları, remote/local state disiplini ve plan/apply yaşam döngüsü",
     "Tek komutta çok VM'li ortam açan OpenTofu modülleri",
     "OpenTofu ile Proxmox Üzerinde Tekrarlanabilir Sunucu Filosu Açmak", (), 2),
    (29, "Q3", "TAM-GAZ", "OpenTofu Gelişmiş Modüller & Dinamik Envanter Köprüsü",
     "OpenTofu çıktılarından Ansible dinamik envanter üretimi, ortam ayrımı (dev/stage) ve drift tespiti",
     "OpenTofu → Ansible uçtan uca otomatik el sıkışma hattı",
     "OpenTofu ve Ansible'ı Temiz Şekilde Bağlamak: Drift Yönetimi ve Dinamik Envanter", (), 2),
    (30, "Q3", "TAM-GAZ", "IaC Sağlamlaştırma & Provisioning Kilometre Taşı",
     "Sıfırdan destroy → apply → SSH hazır bekleme akışının otomatik doğrulanması ve dokümantasyonu",
     "5 dakikada sıfırdan kalkan Proxmox VM filosu demosu",
     "5 Dakikada Yıkıp Yeniden Kurulan Ev Veri Merkezi: Provisioning Mimarim", (), 2),
    (31, "Q3", "TAM-GAZ", "Ansible Modern Araç Zinciri: ansible-navigator & Execution Environments",
     "EX294 modern standardı: ansible-navigator, Execution Environment konteynerleri, ansible.cfg, envanter grupları ve ad-hoc/playbook temelleri",
     "Çalışan ansible-navigator + EE ortamı ve temel sunucu kurulum playbook'ları",
     "Modern Ansible: ansible-navigator ve Execution Environments Neden Önemli?", ("EX294-Core", "EX294-EE"), 2),
    (32, "Q3", "TAM-GAZ", "Ansible Roller, Jinja2 Şablonları, Vault & rhel-system-roles",
     "Tekrar kullanılabilir rol tasarımı, handlers/tags/blocks, Jinja2 dinamik konfigürasyon, Ansible Vault sır yönetimi ve resmi rhel-system-roles",
     "Modüler Linux baz rolü + Vault şifreli değişken yapısı",
     "İdempotent Ansible Rolleri, Vault ve rhel-system-roles ile Temiz Otomasyon", ("EX294-Roles", "EX294-Vault", "EX294-SysRoles"), 2),
    (33, "Q3", "TAM-GAZ", "Ansible ile Depolama, Ağ, Güvenlik & Zamanlanmış İş Otomasyonu",
     "LVM/dosya sistemi, firewalld/SELinux, kullanıcı/sudo, systemd/cron ve paralel filo güncellemelerinin tam Ansible otomasyonu",
     "EX294 sistem otomasyon playbook paketi",
     "100 Sunucuya Aynı Anda Dokunmak: Ansible ile Güvenli Filo Yönetimi", ("EX294-Admin",), 2),
    (34, "Q3", "TAM-GAZ", "Merkezi Kimlik: FreeIPA / LDAP + SSH & Sudo Otomasyonu",
     "Ansible ile FreeIPA sunucu/istemci kurulumu, merkezi kullanıcı/HBAC/sudo kuralları, SSH anahtar dağıtımı ve dahili CA sertifika yaşam döngüsü",
     "Tek komutta FreeIPA'ya katılan otomatik Linux filosu",
     "FreeIPA ve Ansible ile Linux Filosunda Merkezi Kimlik ve Sudo Yönetimi", ("EX294-Admin",), 3),
    (35, "Q3", "TAM-GAZ", "Gözlemlenebilirlik Yığını: Prometheus, Grafana & Node Exporter",
     "Prometheus scrape mimarisi, node_exporter + Proxmox exporter otomatik dağıtımı, anlamlı SLO/uyarı kuralları (Alertmanager) ve Grafana panoları",
     "Ansible ile kurulan otomatik izleme ve alarm yığını",
     "Gürültüsüz İzleme: Prometheus, Grafana ve Alertmanager ile Altyapı Gözlemlenebilirliği", (), 2),
    (36, "Q3", "TAM-GAZ", "Merkezi Loglama (Loki/Promtail) & Altyapı CI/CD (ansible-lint)",
     "Loki + Promtail merkezi log toplama + GitHub Actions üzerinde ansible-lint, syntax-check ve idempotency test hattı",
     "Yeşil CI boru hattı + merkezi log sorgulama panosu",
     "Altyapı Kodunu Yazılım Gibi Test Etmek: Ansible CI/CD ve Loki Loglama", (), 2),
    (37, "Q3", "TAM-GAZ", "Konteyner & Orkestrasyon Vitrini: Podman Quadlets & K8s İzleme",
     "Rootless Podman + systemd Quadlets otomasyonu ve mevcut Kubernetes/konteyner tecrübesinin Prometheus/Loki/Ansible vitrinine entegrasyonu",
     "Ansible ile yönetilen Podman Quadlets + konteyner metrik/log vitrini",
     "Systemd ile Konteyner Yönetmek: Rootless Podman Quadlets ve Gözlemlenebilirlik", (), 2),
    (38, "Q3", "TAM-GAZ", "Q3 Amiral Çıktı #3 Paketleme — Tek Komutla Veri Merkezi",
     "OpenTofu + Ansible + FreeIPA + Monitoring + CI/CD tam akışının labs/q3-iac-datacenter-automation/ altında tek komutta doğrulanması",
     "Tamamlanmış, uçtan uca çalışan Q3 Amiral Projesi",
     "Tek Komutla Veri Merkezi: OpenTofu, Ansible, FreeIPA ve Gözlemlenebilirlik", ("EX294-All",), 3),
    (39, "Q3", "TAM-GAZ", "Zamanlı EX294 Mock Sınavı & Q3 Kapanış",
     "Kendi labında 4 saatlik zamanlı RHCE (EX294) simülasyonu, eksik kapatma ve Q3 portföy güncellemesi",
     "EX294 kontrol listesi %100 işaretli + Q3 bilanço raporu",
     "RHCE (EX294) Seviyesi Ev Labı Provası ve Q3 Otomasyon Çıkarımları", ("EX294-Mock",), 3),

    # Q4 — İzole Canlı Prod Güvenlik Vitrini & Gerçek Piyasa Doğrulaması (04 Eki - 31 Ara)
    (40, "Q4", "PROD+PIYASA", "İzole Q4 VPS Kurulumu & Otomatik CIS Benchmark Hardening",
     "Yalnızca Q4 için ayrı geçici VPS açılışı; Ansible ile CIS Benchmark sertleştirme, SSH/PAM kilitleme, sysctl çekirdek güvenliği",
     "CIS öncesi/sonrası skor karşılaştırmalı otomatik hardening rolü",
     "Ansible ile Otomatik CIS Benchmark Linux Sertleştirme (Öncesi/Sonrası Skorlar)", (), 2),
    (41, "Q4", "PROD+PIYASA", "Sertleştirilmiş Reverse Proxy, TLS Otomasyonu & Auditd",
     "Otomatik TLS sertifika yenileme, güvenlik başlıkları, kısıtlı nftables kuralları ve kritik dosya/komut izleme için auditd politikaları",
     "Sertleştirilmiş canlı uç nokta + auditd kural seti",
     "Üretim Linux Sunucuda auditd, nftables ve TLS Otomasyonu ile Derin Savunma", (), 2),
    (42, "Q4", "PROD+PIYASA", "WireGuard Site-to-Site Tünel & Ev Labı Wazuh/SIEM Kurulumu",
     "İzole Q4 VPS ile evdeki Ubuntu PC arasında şifreli WireGuard tüneli; ev PC'de Wazuh/SIEM kurulumu ve VPS ajan bağlantısı",
     "Çalışan hibrit VPS ↔ Ev PC WireGuard + Wazuh SIEM hattı",
     "Hibrit Güvenlik Mimarisi: WireGuard Tüneli ile Bulut VPS'ten Ev SIEM'ine Log Akışı", (), 2),
    (43, "Q4", "PROD+PIYASA", "Saldırı Tespiti, Log Korelasyonu & Olay Müdahale Tatbikatı",
     "SSH kaba kuvvet, yetki yükseltme ve dosya bütünlüğü (FIM) simülasyonları; CrowdSec/fail2ban + Wazuh korelasyon alarmları ve müdahale runbook'u",
     "Doğrulanmış olay tespit ve müdahale (IR) runbook'u",
     "Kendi Sunucuma Saldırdım: Wazuh, auditd ve CrowdSec ile Gerçek Zamanlı Tespit", (), 2),
    (44, "Q4", "PROD+PIYASA", "Sıfırdan Yık-Kur Felaket Kurtarma (DR) Tatbikatı",
     "İzole Q4 VPS'in kasıtlı sıfırlanması, şifreli yedek + IaC/Ansible ile yeniden kurulması, gerçek RTO ve RPO sürelerinin ölçümü",
     "Ölçülmüş RTO/RPO raporlu yık-kur DR kanıtı",
     "Üretim Sunucuyu Kasıtlı Sildim: IaC ve Yedekten Sıfırdan Kurtarma (RTO/RPO Raporu)", (), 3),
    (45, "Q4", "PROD+PIYASA", "Q4 Amiral Çıktı #4 Paketleme — Canlı Prod Güvenlik Vitrini",
     "labs/q4-prod-security-showcase/ reposunun mimari şema, Ansible hardening rolleri ve güvenlik/DR raporuyla tamamlanması",
     "Tamamlanmış Q4 Amiral Projesi (geçici VPS sonrası güvenli kapanış planlı)",
     "İzole Üretim Güvenlik Vitrini: CIS Hardening, WireGuard SIEM ve Sıfırdan DR", (), 3),
    (46, "Q4", "PROD+PIYASA", "Portföy, GitHub & Blog Final Denetimi",
     "4 Amiral Proje README/diyagram denetimi, blog arşivi kırık link kontrolü ve kamuya açık teknik profilin son cilası",
     "Uçtan uca doğrulanmış 4 Amiral Proje + EN/TR blog vitrini",
     "46 Haftada Sıfırdan Kurulan Sistem Mühendisliği Portföyümün Mimarisi", (), 3),
    (47, "Q4", "PROD+PIYASA", "Mimari Sprint #1: Büyük Ölçekli Altyapı & Sistem Tasarımı",
     "Yüksek erişilebilirlikli çok lokasyonlu Linux/Proxmox/ağ mimarisi vaka çalışmaları ve zamanlı sistem tasarımı provaları",
     "2 adet belgelenmiş uçtan uca altyapı sistem tasarımı vaka analizi",
     "Çok Lokasyonlu Yüksek Erişilebilirlikli Linux Altyapısı Nasıl Tasarlanır?", (), 2),
    (48, "Q4", "PROD+PIYASA", "Mimari Sprint #2: Canlı Linux & Ağ Troubleshooting Provası",
     "Zamanlı karmaşık arıza senaryoları (kernel/I-O darboğazı, paket kaybı, DNS/TLS/SELinux zincir arızaları) ve kök neden analizi",
     "10 zamanlı ileri seviye troubleshooting notu ve karar ağacı",
     "Baskı Altında Sorun Çözmek: Linux ve Ağ Arızalarında Sistematik Kök Neden Analizi", (), 2),
    (49, "Q4", "PROD+PIYASA", "Mimari Sprint #3: Olay Müdahale (Postmortem) & Zayıf Nokta Kapatma",
     "Q1–Q4 boyunca tespit edilen tüm teknik kör noktaların lab pratiğiyle kapatılması ve blameless postmortem yazım standardı",
     "Kapatılmış yıllık teknik eksik listesi + örnek postmortem şablonu",
     "Gerçekçi Postmortem Yazmak: Altyapı Arızalarından Kalıcı Sistem Dersleri Çıkarmak", (), 2),
    (50, "Q4", "PROD+PIYASA", "Mimari Sprint #4: Uçtan Uca Teknik Yetkinlik Doğrulaması",
     "Q1–Q4 tüm labların sıfırdan tekrarlanabilirlik denetimi, teknik derinlik öz-değerlendirmesi ve yıl sonu öne çıkan bulguların derlenmesi",
     "Doğrulanmış 2027 uçtan uca teknik yetkinlik matrisi",
     "2027 Teknik Yetkinlik Değerlendirmesi: Teoriden Üretim Seviyesine", (), 2),
    (51, "Q4", "PROD+PIYASA", "2027 Teknik Temizlik, Arşivleme & Açık Eksik Kapatma",
     "4 Amiral Proje ve blogun son kırık link/OPSEC taraması, geçici Q4 VPS kapatma kontrolü, yıl boyu öğrenilen İngilizce kalıpların özeti",
     "Sıfır hatalı, eksiksiz 2027 mühendislik arşivi",
     "50 Hafta Teknik İngilizce Yazmak Bana Ne Kattı?", (), 2),
    (52, "Q4", "PROD+PIYASA", "2027 Büyük Kapanış & 2028 Stratejisi",
     "31 Aralık 2027 yıl sonu teknik bilançosu (4 Amiral Proje, ~48 EN/TR yazı, EX200/EX294 mock, otomasyon ve güvenlik çıktıları) ve 2028 teknik rotası",
     "2027 Yıl Sonu Raporu + 2028 yol haritası taslağı",
     "2027 Maratonu Bitti: 52 Haftada Plana Sadık Kalmanın Somut Sonuçları", (), 3),
)


WEEKS: tuple[WeekSpec, ...] = tuple(
    WeekSpec(
        code=f"W{idx:02d}",
        quarter=quarter,
        start_date=_week_dates(idx)[0],
        end_date=_week_dates(idx)[1],
        mode=mode,
        title=title,
        tech_focus=tech_focus,
        deliverable=deliverable,
        blog_topic=blog_topic,
        exam_refs=exam_refs,
        linkedin_quota=linkedin_quota,
    )
    for idx, quarter, mode, title, tech_focus, deliverable, blog_topic, exam_refs, linkedin_quota in _RAW_SPECS
)

_WEEKS_BY_CODE: dict[str, WeekSpec] = {w.code: w for w in WEEKS}


def get_week_for_date(target: dt.date) -> WeekSpec | None:
    for w in WEEKS:
        if w.start_date <= target <= w.end_date:
            return w
    return None


def get_week_by_code(code: str) -> WeekSpec | None:
    return _WEEKS_BY_CODE.get(code.strip().upper())


def render_master_plan() -> str:
    lines = [
        "# 2027 Maratonu — 53 Haftalık Ana Yol Haritası (`W00–W52`)",
        "",
        "> **Tek Kaynak:** Bu dosya `araclar/plan_data.py` üzerinden deterministik olarak üretilir.",
        "> **Zaman Tabanı:** Hafta içi `1.5–2 sa/gün` + Hafta sonu `3–4 sa` garanti taban. Akademik koruma pencerelerinde teknik tempo minimum bakım moduna çekilir.",
        "",
    ]
    quarter_headers = {
        "Q0": "## Faz 0 (`W00–W02`) — Akademik Koruma & Maraton Başlangıcı",
        "Q1": "## Q1 (`W03–W13`) — Hardened Linux (`EX200 v10`) & Ağ/Firewall + Sektör Kalibrasyonu",
        "Q2": "## Q2 (`W14–W26`) — Kurumsal Proxmox VE HA & VMware Göçü + Mezuniyet",
        "Q3": "## Q3 (`W27–W39`) — Tek Komutla Veri Merkezi (OpenTofu + Ansible `EX294` + FreeIPA + İzleme)",
        "Q4": "## Q4 (`W40–W52`) — İzole Canlı Prod Güvenlik Vitrini & Yetkinlik Doğrulaması",
    }
    current_q = None
    for w in WEEKS:
        if w.quarter != current_q:
            current_q = w.quarter
            lines.extend([
                quarter_headers[current_q],
                "",
                "| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |",
                "| :--- | :--- | :--- | :--- | :--- | :--- | :---: |",
            ])
        date_span = f"`{w.start_date.isoformat()} → {w.end_date.isoformat()}`"
        link = f"[{w.code}](../haftalar/{w.quarter}/{w.code}.md)"
        lines.append(
            f"| {link} | {date_span} | `{w.mode}` | {w.title} | {w.deliverable} | {w.blog_topic} | {w.linkedin_quota} |"
        )
        if w.code in ("W02", "W13", "W26", "W39", "W52"):
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_public_week(week: WeekSpec) -> str:
    exam_line = ", ".join(week.exam_refs) if week.exam_refs else "Yok / Akademik veya Mimari Odak"
    return "\n".join([
        f"# {week.code} ({week.quarter}) — {week.title}",
        "",
        f"- **Tarih Aralığı:** `{week.start_date.isoformat()}` → `{week.end_date.isoformat()}`",
        f"- **Mod:** `{week.mode}`",
        f"- **Sınav Kontrol Listesi Eşleşmesi:** `{exam_line}`",
        f"- **LinkedIn Hedefi:** `{week.linkedin_quota}` EN/TR gönderi",
        "",
        "## Teknik Odak",
        week.tech_focus,
        "",
        "## Somut Haftalık Çıktılar",
        f"- [ ] **Ana Teslimat:** {week.deliverable}",
        "- [ ] **Günlük TIL Zinciri:** En az 5/7 gün (`gunluk-til/`) — 2 gün üst üste boşluk yok",
        f"- [ ] **Haftalık Blog (`EN / TR`):** {week.blog_topic}",
        f"- [ ] **LinkedIn Paylaşımı:** `{week.linkedin_quota}` EN/TR gönderi",
        "",
        "## Hafta Sonu Özet Notları *(Hafta kapanışında doldurulur)*",
        "- **Tamamlananlar:**",
        "- **Üretilen Lab / Komut / Linkler:**",
        "- **Bir Sonraki Haftaya Devredenler:**",
        "",
    ])


def render_private_feedback(week: WeekSpec) -> str:
    return "\n".join([
        f"# {week.code} Özel Hafta Sonu Geri Bildirim & Hesap Verebilirlik ({week.start_date.isoformat()} → {week.end_date.isoformat()})",
        "",
        f"- **Çeyrek / Mod:** `{week.quarter}` / `{week.mode}`",
        f"- **Haftanın Başlığı:** {week.title}",
        f"- **Ana Teslimat:** {week.deliverable}",
        "",
        "## 1. Skor Kartı *(Yeşil / Sarı / Kırmızı)*",
        "| Alan | Hedef | Gerçekleşen | Durum |",
        "| :--- | :--- | :--- | :---: |",
        f"| Ana Teslimat / Lab | {week.deliverable} | | |",
        "| Günlük TIL | 5–7 / 7 gün | /7 | |",
        "| Okul Koruma (varsa) | Planlanan blok | | |",
        f"| Haftalık Blog (`tr.md` → `en-draft.md` → `en.md`) | {week.blog_topic} | | |",
        f"| LinkedIn (`EN/TR`) | {week.linkedin_quota} gönderi | | |",
        "",
        "## 2. İngilizce Çeviri İncelemesi (`en-draft.md` → `en.md`)",
        "- **İncelenen Yazı:**",
        "- **Öne Çıkan 3 Teknik İngilizce Düzeltmesi:**",
        "  1.",
        "  2.",
        "  3.",
        "",
        "## 3. Teknik Derinlik Sorgusu (3 Canlı Arıza / Mimari Senaryo Sorusu)",
        "1. **Soru 1:**",
        "   - *Cevabım / Değerlendirme:*",
        "2. **Soru 2:**",
        "   - *Cevabım / Değerlendirme:*",
        "3. **Soru 3:**",
        "   - *Cevabım / Değerlendirme:*",
        "",
        "## 4. HAYIR & OPSEC Denetimi",
        "- [ ] Gelen yan fikirler `HAYIR-KUTUGU.md` içine işlendi",
        "- [ ] `python3 araclar/hafta.py check` exit `0` verdi",
        "- [ ] `site/build.py` hatasız derlendi ve `git push` yapıldı",
        "",
        "## 5. Kök Neden & Gelecek Hafta Kilidi",
        "- **Bu hafta neyi yavaşlattı / zorladı?**",
        "- **Gelecek haftanın 3 kilit teslimatı:**",
        "  1.",
        "  2.",
        "  3.",
        "",
    ])


def _write_if_needed(path: Path, content: str, force: bool, stats: dict[str, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if force:
            path.write_text(content, encoding="utf-8")
            stats["updated"] += 1
        else:
            stats["skipped"] += 1
        return
    path.write_text(content, encoding="utf-8")
    stats["created"] += 1


def generate_marathon_files(
    public_root: Path,
    private_root: Path | None = None,
    force: bool = False,
) -> dict[str, int]:
    stats = {"created": 0, "skipped": 0, "updated": 0}
    _write_if_needed(public_root / "roadmap" / "2027-master-plan.md", render_master_plan(), force, stats)
    for week in WEEKS:
        pub_path = public_root / "haftalar" / week.quarter / f"{week.code}.md"
        _write_if_needed(pub_path, render_public_week(week), force, stats)
        if private_root is not None:
            priv_path = private_root / "feedback" / week.quarter / f"{week.code}-ozel.md"
            _write_if_needed(priv_path, render_private_feedback(week), force, stats)
    return stats


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="2027 Maratonu 53 haftalık plan ve dosya üreteci")
    parser.add_argument("--public-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--private-root", type=Path, default=None)
    parser.add_argument("--force", action="store_true", help="Mevcut dosyaların üzerine yaz")
    args = parser.parse_args(list(argv) if argv is not None else None)
    stats = generate_marathon_files(args.public_root, args.private_root, force=args.force)
    print(f"created={stats['created']} updated={stats['updated']} skipped={stats['skipped']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
