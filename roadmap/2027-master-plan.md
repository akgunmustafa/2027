# 2027 Maratonu — 53 Haftalık Ana Yol Haritası (`W00–W52`)

> **Tek Kaynak:** Bu dosya `araclar/plan_data.py` üzerinden deterministik olarak üretilir.
> **Zaman Tabanı:** Hafta içi `1.5–2 sa/gün` + Hafta sonu `3–4 sa` garanti taban. Akademik koruma pencerelerinde teknik tempo minimum bakım moduna çekilir.

## Faz 0 (`W00–W02`) — Akademik Koruma & Maraton Başlangıcı

| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| [W00](../haftalar/Q0/W00.md) | `2026-12-30 → 2027-01-03` | `FINAL-HAZIRLIK` | Maraton Açılışı & Akademik Koruma Başlangıcı | 2027 public vitrin, EN/TR statik blog ve ilk TIL kaydı canlı | 2027 Mühendislik Manifestosu: Yan Uygulamalardan Derin Altyapıya | 1 |
| [W01](../haftalar/Q0/W01.md) | `2027-01-04 → 2027-01-10` | `FINAL-HAZIRLIK` | Akademik Koruma — Yoğun Sınav Hazırlığı | Günlük 10 dk TIL zinciri korunarak sınav hazırlık bloklarının tamamlanması | Kısa Not: İşletim Sistemleri Teorisi ile Gerçek Linux Çekirdeği Arasındaki Köprü | 1 |
| [W02](../haftalar/Q0/W02.md) | `2027-01-11 → 2027-01-17` | `FINAL-SINAV` | Akademik Koruma — Güz Final Haftası | İlk 4 finalin tamamlanması ve hafta sonu ağ/etkileşim son tekrarı | Yayın Yok (Sınav Haftası Koruma — Kısa LinkedIn Güncellemesi) | 1 |

## Q1 (`W03–W13`) — Hardened Linux (`EX200 v10`) & Ağ/Firewall + Sektör Kalibrasyonu

| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| [W03](../haftalar/Q1/W03.md) | `2027-01-18 → 2027-01-24` | `GECIS` | Q1 Başlangıcı: Sektör Beceri Kalibrasyonu & Lab Planı | Güncellenmiş Q1–Q4 teknik öncelik matrisi + labs/README.md donanım/CPU (x86-64-v3) profili | 2027 Sistem Mühendisliği Yetkinlik Haritası: Sektör Gerçekte Neye Yatırım Yapıyor? | 2 |
| [W04](../haftalar/Q1/W04.md) | `2027-01-25 → 2027-01-31` | `TAM-GAZ` | Ubuntu KVM/libvirt Lab Kurulumu & Temel Linux Araçları | 3 VM'li temel KVM lab ağı + otomatik VM kurulum notları | Ev Bilgisayarıyla Tekrarlanabilir Linux KVM/libvirt Labı Nasıl Kurulur? | 2 |
| [W05](../haftalar/Q1/W05.md) | `2027-02-01 → 2027-02-07` | `TAM-GAZ` | Boot Süreci, GRUB, Systemd Servisleri & Timers | Break-Fix Senaryoları #1–#3 (bozuk GRUB, hatalı fstab, takılan systemd servisi) | Linux Açılmadığında Panik Yok: GRUB, initramfs ve systemd Kurtarma Rehberi | 2 |
| [W06](../haftalar/Q1/W06.md) | `2027-02-08 → 2027-02-14` | `TAM-GAZ` | LVM, XFS/ext4 Depolama, fstab & autofs | Break-Fix Senaryoları #4–#6 (dolu LV genişletme, bozuk fstab, autofs haritalama) | Canlı Linux Sunucuda Kesintisiz LVM ve autofs Yönetimi | 2 |
| [W07](../haftalar/Q1/W07.md) | `2027-02-15 → 2027-02-21` | `OKUL+MARATON` | DNF5, Flatpak, Kullanıcı/Sudo & Bash Otomasyonu | Break-Fix #7–#8 + üretim tarzı Bash sunucu sağlık/denetim betiği | RHEL 10 ile Gelen DNF5, systemd Timers ve Hataya Dayanıklı Bash Betikleri | 2 |
| [W08](../haftalar/Q1/W08.md) | `2027-02-22 → 2027-02-28` | `OKUL+MARATON` | SELinux Derinlik, Journald/Rsyslog & Performans Analizi | Break-Fix #9–#10 (SELinux erişim reddi çözümü + I/O-CPU darboğaz raporu) | SELinux'u Kapatmak Çözüm Değil: 10 Dakikada Enforcing Hata Ayıklama | 2 |
| [W09](../haftalar/Q1/W09.md) | `2027-03-01 → 2027-03-07` | `OKUL+MARATON` | Linux Ağ Yığını: nmcli, Bridge, 802.1Q VLAN & LACP Bonding | Çok VLAN'lı Linux router/bridge topolojisi + Break-Fix #11–#12 | Sunucu Tarafında VLAN, Linux Bridge ve LACP Bonding Mimarisi | 2 |
| [W10](../haftalar/Q1/W10.md) | `2027-03-08 → 2027-03-14` | `OKUL+MARATON` | Firewalld & nftables Politika Mimarisi | Çok bölgeli Linux firewall kuralları + Break-Fix #13 | firewalld'nin Altında Ne Var? Üretim Odaklı nftables Güvenlik Tasarımı | 2 |
| [W11](../haftalar/Q1/W11.md) | `2027-03-15 → 2027-03-21` | `OKUL+MARATON` | Paket Analizi (tcpdump/tshark), DNS/DHCP & Ağ Arıza Avı | Break-Fix #14–#15 (MTU kara deliği ve DNS/firewall kaynaklı paket kaybı) | Sorun Ağda mı Sunucuda mı? tcpdump ile Gerçek Paket Analizi Senaryoları | 2 |
| [W12](../haftalar/Q1/W12.md) | `2027-03-22 → 2027-03-28` | `OKUL+MARATON` | Q1 Amiral Çıktı #1 Paketleme — 15 Break-Fix Labı | labs/q1-linux-network-breakfix/ eksiksiz ve doğrulanabilir sürüm | 15 Gerçek Linux & Ağ Arıza Senaryosu: Açık Kaynak Break-Fix Lab Paketi | 3 |
| [W13](../haftalar/Q1/W13.md) | `2027-03-29 → 2027-04-04` | `OKUL+MARATON` | 3 Saatlik Zamanlı EX200 v10 Mock Sınavı & Q1 Kapanış | EX200 v10 kontrol listesi %100 işaretli + Q1 bilanço raporu | Sıfır Bütçeyle RHCSA (EX200 v10) Seviyesini Ev Labında Nasıl Test Ettim? | 3 |

## Q2 (`W14–W26`) — Kurumsal Proxmox VE HA & VMware Göçü + Mezuniyet

| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| [W14](../haftalar/Q2/W14.md) | `2027-04-05 → 2027-04-11` | `VIZE-KORUMA` | Akademik Koruma — Bahar Ara Sınav Hazırlığı | Vize çalışma takvimi yürütülür; zincir bozulmaz | Kısa Not: Broadcom Sonrası Kurumsal Sanallaştırma Mimarisine Geçiş Notları | 1 |
| [W15](../haftalar/Q2/W15.md) | `2027-04-12 → 2027-04-18` | `VIZE-KORUMA` | Akademik Koruma — Bahar Ara Sınav Haftası | Tüm Bahar ara sınavlarının tamamlanması | Yayın Yok (Ara Sınav Koruma — Kısa LinkedIn Güncellemesi) | 1 |
| [W16](../haftalar/Q2/W16.md) | `2027-04-19 → 2027-04-25` | `OKUL+MARATON` | Nested Proxmox VE Küme Kurulumu & Corosync Mimarisi | Çalışan çok düğümlü Proxmox VE kümesi + ağ/quorum diyagramı | Tek Masaüstü PC Üzerinde 3 Düğümlü Nested Proxmox VE Kümesi Kurmak | 2 |
| [W17](../haftalar/Q2/W17.md) | `2027-04-26 → 2027-05-02` | `OKUL+MARATON` | Yüksek Erişilebilirlik (HA), Quorum & Split-Brain Tatbikatı | Belgelenmiş canlı node-failover ve split-brain önleme testi | Proxmox HA Gerçekten Nasıl Çalışır? Quorum, Fencing ve Split-Brain Testi | 2 |
| [W18](../haftalar/Q2/W18.md) | `2027-05-03 → 2027-05-09` | `OKUL+MARATON` | Depolama Mimarisi: ZFS Replikasyonu & Ceph (Ölçekli) | Storage karşılaştırma raporu + ZFS/Ceph arızalı disk kurtarma runbook'u | Proxmox İçin Depolama Seçimi: ZFS Replikasyon vs. Ceph Kümesi | 2 |
| [W19](../haftalar/Q2/W19.md) | `2027-05-10 → 2027-05-16` | `OKUL+MARATON` | Proxmox SDN (VLAN / VXLAN) & Küme Güvenlik Duvarı | Çok katmanlı (DMZ/App/DB) izole SDN + firewall lab topolojisi | Proxmox SDN ve Çok Katmanlı Güvenlik Duvarı ile Ağ Segmentasyonu | 2 |
| [W20](../haftalar/Q2/W20.md) | `2027-05-17 → 2027-05-23` | `OKUL+MARATON` | Proxmox Backup Server (PBS) & Yedekleme Mühendisliği | Doğrulanmış PBS yedekleme politikası ve geri yükleme süre raporu | Test Edilmeyen Yedek Yedek Değildir: Proxmox Backup Server (PBS) Mimarisi | 2 |
| [W21](../haftalar/Q2/W21.md) | `2027-05-24 → 2027-05-30` | `OKUL+MARATON` | VMware → Proxmox VE Göç Laboratuvarı (OVA/VMDK & ESXi) | Tekrarlanabilir VMware→Proxmox göç kontrol listesi ve test raporu | Broadcom Sonrası VMware'den Proxmox VE'ye Sorunsuz Göç Rehberi | 3 |
| [W22](../haftalar/Q2/W22.md) | `2027-05-31 → 2027-06-06` | `FINAL-KORUMA` | Akademik Koruma — Bahar Final Başlangıcı | Mezuniyet final sınavlarına tam odak | Yayın Yok (Final Haftası Koruma — Kısa LinkedIn Güncellemesi) | 1 |
| [W23](../haftalar/Q2/W23.md) | `2027-06-07 → 2027-06-13` | `FINAL-KORUMA` | Akademik Koruma — Bahar Finalleri & MEZUNİYET | Tüm derslerin tamamlanması ve diploma kırmızı çizgisinin geçilmesi | Yayın Yok (Mezuniyet Haftası — Kısa Kutlama & Q2 Devam Güncellemesi) | 1 |
| [W24](../haftalar/Q2/W24.md) | `2027-06-14 → 2027-06-20` | `AMIRAL-KAPAT` | Canlı Felaket Kurtarma (DR) Tatbikatı | Ölçülmüş RTO/RPO değerleriyle DR tatbikat raporu | Proxmox Kümesinde Kasıtlı Arıza: Canlı Düğüm Kaybı ve PBS Kurtarma Testi | 2 |
| [W25](../haftalar/Q2/W25.md) | `2027-06-21 → 2027-06-27` | `AMIRAL-KAPAT` | Q2 Amiral Çıktı #2 Paketleme & Mimari Dokümantasyon | Tamamlanmış, yeniden üretilebilir Q2 Amiral Projesi | Kurumsal Proxmox VE Mimarisi: Küme, Depolama, SDN ve Göç Vaka Analizi | 3 |
| [W26](../haftalar/Q2/W26.md) | `2027-06-28 → 2027-07-04` | `AMIRAL-KAPAT` | Yarı Yıl Bilançosu & Q3 IaC Hazırlığı | Güncel 2027 portföy özeti + yarı yıl maraton raporu | 2027 İlk 6 Ay Bilançosu: Mezuniyet, Linux Temeli ve Proxmox HA Labı | 3 |

## Q3 (`W27–W39`) — Tek Komutla Veri Merkezi (OpenTofu + Ansible `EX294` + FreeIPA + İzleme)

| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| [W27](../haftalar/Q3/W27.md) | `2027-07-05 → 2027-07-11` | `TAM-GAZ` | Cloud-Init & Packer ile Altın VM Şablonları | Otomatik golden template Packer/Cloud-Init kodu | Manuel ISO Kurulumunu Bırakın: Proxmox + Packer + Cloud-Init Altın İmajlar | 2 |
| [W28](../haftalar/Q3/W28.md) | `2027-07-12 → 2027-07-18` | `TAM-GAZ` | OpenTofu / Terraform ile Proxmox Altyapı Kodlaması | Tek komutta çok VM'li ortam açan OpenTofu modülleri | OpenTofu ile Proxmox Üzerinde Tekrarlanabilir Sunucu Filosu Açmak | 2 |
| [W29](../haftalar/Q3/W29.md) | `2027-07-19 → 2027-07-25` | `TAM-GAZ` | OpenTofu Gelişmiş Modüller & Dinamik Envanter Köprüsü | OpenTofu → Ansible uçtan uca otomatik el sıkışma hattı | OpenTofu ve Ansible'ı Temiz Şekilde Bağlamak: Drift Yönetimi ve Dinamik Envanter | 2 |
| [W30](../haftalar/Q3/W30.md) | `2027-07-26 → 2027-08-01` | `TAM-GAZ` | IaC Sağlamlaştırma & Provisioning Kilometre Taşı | 5 dakikada sıfırdan kalkan Proxmox VM filosu demosu | 5 Dakikada Yıkıp Yeniden Kurulan Ev Veri Merkezi: Provisioning Mimarim | 2 |
| [W31](../haftalar/Q3/W31.md) | `2027-08-02 → 2027-08-08` | `TAM-GAZ` | Ansible Modern Araç Zinciri: ansible-navigator & Execution Environments | Çalışan ansible-navigator + EE ortamı ve temel sunucu kurulum playbook'ları | Modern Ansible: ansible-navigator ve Execution Environments Neden Önemli? | 2 |
| [W32](../haftalar/Q3/W32.md) | `2027-08-09 → 2027-08-15` | `TAM-GAZ` | Ansible Roller, Jinja2 Şablonları, Vault & rhel-system-roles | Modüler Linux baz rolü + Vault şifreli değişken yapısı | İdempotent Ansible Rolleri, Vault ve rhel-system-roles ile Temiz Otomasyon | 2 |
| [W33](../haftalar/Q3/W33.md) | `2027-08-16 → 2027-08-22` | `TAM-GAZ` | Ansible ile Depolama, Ağ, Güvenlik & Zamanlanmış İş Otomasyonu | EX294 sistem otomasyon playbook paketi | 100 Sunucuya Aynı Anda Dokunmak: Ansible ile Güvenli Filo Yönetimi | 2 |
| [W34](../haftalar/Q3/W34.md) | `2027-08-23 → 2027-08-29` | `TAM-GAZ` | Merkezi Kimlik: FreeIPA / LDAP + SSH & Sudo Otomasyonu | Tek komutta FreeIPA'ya katılan otomatik Linux filosu | FreeIPA ve Ansible ile Linux Filosunda Merkezi Kimlik ve Sudo Yönetimi | 3 |
| [W35](../haftalar/Q3/W35.md) | `2027-08-30 → 2027-09-05` | `TAM-GAZ` | Gözlemlenebilirlik Yığını: Prometheus, Grafana & Node Exporter | Ansible ile kurulan otomatik izleme ve alarm yığını | Gürültüsüz İzleme: Prometheus, Grafana ve Alertmanager ile Altyapı Gözlemlenebilirliği | 2 |
| [W36](../haftalar/Q3/W36.md) | `2027-09-06 → 2027-09-12` | `TAM-GAZ` | Merkezi Loglama (Loki/Promtail) & Altyapı CI/CD (ansible-lint) | Yeşil CI boru hattı + merkezi log sorgulama panosu | Altyapı Kodunu Yazılım Gibi Test Etmek: Ansible CI/CD ve Loki Loglama | 2 |
| [W37](../haftalar/Q3/W37.md) | `2027-09-13 → 2027-09-19` | `TAM-GAZ` | Konteyner & Orkestrasyon Vitrini: Podman Quadlets & K8s İzleme | Ansible ile yönetilen Podman Quadlets + konteyner metrik/log vitrini | Systemd ile Konteyner Yönetmek: Rootless Podman Quadlets ve Gözlemlenebilirlik | 2 |
| [W38](../haftalar/Q3/W38.md) | `2027-09-20 → 2027-09-26` | `TAM-GAZ` | Q3 Amiral Çıktı #3 Paketleme — Tek Komutla Veri Merkezi | Tamamlanmış, uçtan uca çalışan Q3 Amiral Projesi | Tek Komutla Veri Merkezi: OpenTofu, Ansible, FreeIPA ve Gözlemlenebilirlik | 3 |
| [W39](../haftalar/Q3/W39.md) | `2027-09-27 → 2027-10-03` | `TAM-GAZ` | Zamanlı EX294 Mock Sınavı & Q3 Kapanış | EX294 kontrol listesi %100 işaretli + Q3 bilanço raporu | RHCE (EX294) Seviyesi Ev Labı Provası ve Q3 Otomasyon Çıkarımları | 3 |

## Q4 (`W40–W52`) — İzole Canlı Prod Güvenlik Vitrini & Yetkinlik Doğrulaması

| Hafta | Tarih | Mod | Odak Başlığı | Somut Çıktı | Haftalık Blog Konusu | LinkedIn |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| [W40](../haftalar/Q4/W40.md) | `2027-10-04 → 2027-10-10` | `PROD+PIYASA` | İzole Q4 VPS Kurulumu & Otomatik CIS Benchmark Hardening | CIS öncesi/sonrası skor karşılaştırmalı otomatik hardening rolü | Ansible ile Otomatik CIS Benchmark Linux Sertleştirme (Öncesi/Sonrası Skorlar) | 2 |
| [W41](../haftalar/Q4/W41.md) | `2027-10-11 → 2027-10-17` | `PROD+PIYASA` | Sertleştirilmiş Reverse Proxy, TLS Otomasyonu & Auditd | Sertleştirilmiş canlı uç nokta + auditd kural seti | Üretim Linux Sunucuda auditd, nftables ve TLS Otomasyonu ile Derin Savunma | 2 |
| [W42](../haftalar/Q4/W42.md) | `2027-10-18 → 2027-10-24` | `PROD+PIYASA` | WireGuard Site-to-Site Tünel & Ev Labı Wazuh/SIEM Kurulumu | Çalışan hibrit VPS ↔ Ev PC WireGuard + Wazuh SIEM hattı | Hibrit Güvenlik Mimarisi: WireGuard Tüneli ile Bulut VPS'ten Ev SIEM'ine Log Akışı | 2 |
| [W43](../haftalar/Q4/W43.md) | `2027-10-25 → 2027-10-31` | `PROD+PIYASA` | Saldırı Tespiti, Log Korelasyonu & Olay Müdahale Tatbikatı | Doğrulanmış olay tespit ve müdahale (IR) runbook'u | Kendi Sunucuma Saldırdım: Wazuh, auditd ve CrowdSec ile Gerçek Zamanlı Tespit | 2 |
| [W44](../haftalar/Q4/W44.md) | `2027-11-01 → 2027-11-07` | `PROD+PIYASA` | Sıfırdan Yık-Kur Felaket Kurtarma (DR) Tatbikatı | Ölçülmüş RTO/RPO raporlu yık-kur DR kanıtı | Üretim Sunucuyu Kasıtlı Sildim: IaC ve Yedekten Sıfırdan Kurtarma (RTO/RPO Raporu) | 3 |
| [W45](../haftalar/Q4/W45.md) | `2027-11-08 → 2027-11-14` | `PROD+PIYASA` | Q4 Amiral Çıktı #4 Paketleme — Canlı Prod Güvenlik Vitrini | Tamamlanmış Q4 Amiral Projesi (geçici VPS sonrası güvenli kapanış planlı) | İzole Üretim Güvenlik Vitrini: CIS Hardening, WireGuard SIEM ve Sıfırdan DR | 3 |
| [W46](../haftalar/Q4/W46.md) | `2027-11-15 → 2027-11-21` | `PROD+PIYASA` | Portföy, GitHub & Blog Final Denetimi | Uçtan uca doğrulanmış 4 Amiral Proje + EN/TR blog vitrini | 46 Haftada Sıfırdan Kurulan Sistem Mühendisliği Portföyümün Mimarisi | 3 |
| [W47](../haftalar/Q4/W47.md) | `2027-11-22 → 2027-11-28` | `PROD+PIYASA` | Mimari Sprint #1: Büyük Ölçekli Altyapı & Sistem Tasarımı | 2 adet belgelenmiş uçtan uca altyapı sistem tasarımı vaka analizi | Çok Lokasyonlu Yüksek Erişilebilirlikli Linux Altyapısı Nasıl Tasarlanır? | 2 |
| [W48](../haftalar/Q4/W48.md) | `2027-11-29 → 2027-12-05` | `PROD+PIYASA` | Mimari Sprint #2: Canlı Linux & Ağ Troubleshooting Provası | 10 zamanlı ileri seviye troubleshooting notu ve karar ağacı | Baskı Altında Sorun Çözmek: Linux ve Ağ Arızalarında Sistematik Kök Neden Analizi | 2 |
| [W49](../haftalar/Q4/W49.md) | `2027-12-06 → 2027-12-12` | `PROD+PIYASA` | Mimari Sprint #3: Olay Müdahale (Postmortem) & Zayıf Nokta Kapatma | Kapatılmış yıllık teknik eksik listesi + örnek postmortem şablonu | Gerçekçi Postmortem Yazmak: Altyapı Arızalarından Kalıcı Sistem Dersleri Çıkarmak | 2 |
| [W50](../haftalar/Q4/W50.md) | `2027-12-13 → 2027-12-19` | `PROD+PIYASA` | Mimari Sprint #4: Uçtan Uca Teknik Yetkinlik Doğrulaması | Doğrulanmış 2027 uçtan uca teknik yetkinlik matrisi | 2027 Teknik Yetkinlik Değerlendirmesi: Teoriden Üretim Seviyesine | 2 |
| [W51](../haftalar/Q4/W51.md) | `2027-12-20 → 2027-12-26` | `PROD+PIYASA` | 2027 Teknik Temizlik, Arşivleme & Açık Eksik Kapatma | Sıfır hatalı, eksiksiz 2027 mühendislik arşivi | 50 Hafta Teknik İngilizce Yazmak Bana Ne Kattı? | 2 |
| [W52](../haftalar/Q4/W52.md) | `2027-12-27 → 2027-12-31` | `PROD+PIYASA` | 2027 Büyük Kapanış & 2028 Stratejisi | 2027 Yıl Sonu Raporu + 2028 yol haritası taslağı | 2027 Maratonu Bitti: 52 Haftada Plana Sadık Kalmanın Somut Sonuçları | 3 |
