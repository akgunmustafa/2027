# Sınav-Seviyesi Yetkinlik Kontrol Listesi (`EX200 v10` & `EX294`)

> **Strateji:** 2027 sertifika sınav bütçesi `$0`. Bu liste pasif ezber müfredatı değil; gerçek üretim ve Break-Fix lablarımızda hiçbir temel kör nokta bırakmamak için kullandığımız **sınav-standardı doğrulama kontrol listesidir**. Hedef: Q1 sonunda `EX200 v10`, Q3 sonunda `EX294` sınavına yarın girsek geçecek pratik seviye.

---

## Bölüm 1 — RHCSA (`EX200 v10` — RHEL 10 / Rocky 10) · Q1 (`W04–W13`)

> **Donanım Notu (`W04`):** RHEL 10 / Rocky 10 `x86-64-v3` (AVX2) CPU gerektirir. Ev PC'si `x86-64-v3` desteklemiyorsa aynı kontrol listesi Rocky/Alma 9 ile uygulanır (`dnf5`/`Flatpak` farkı not düşülür).

| Kod | EX200 v10 Hedef Alanı | Kapsam (Canlı Terminal Pratiği) | Hedef Hafta | Lab / Doğrulama | Durum |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `EX200-Essential` | Temel Komut Satırı Araçları | I/O yönlendirme, pipe, `grep`/regex, `tar`/`gzip`/`bzip2`/`xz`, hard/soft link, dosya izinleri, SSH | `W04` | `labs/q1-linux-network-breakfix/` | [ ] |
| `EX200-Scripting` | Basit Kabuk Betikleri | Koşullar, döngüler, çıkış kodları, konumsal parametreler, güvenli otomasyon betikleri (`set -euo pipefail`) | `W07` | `labs/q1-linux-network-breakfix/` | [ ] |
| `EX200-Operate` | Çalışan Sistemleri İşletme | GRUB/initramfs kurtarma, root parola sıfırlama, boot target, süreç/öncelik (`nice`/`renice`), `tuned`, `journald`/`rsyslog` | `W05`, `W08` | Break-Fix `#1–#3`, `#10` | [ ] |
| `EX200-Timers` | Zamanlanmış Görevler | `systemd` servisleri ve **`systemd timers`** (modern cron alternatifi), kalıcı açılış doğrulaması | `W05` | Break-Fix `#3` | [ ] |
| `EX200-Storage` | Yerel Depolama (LVM) | MBR/GPT bölütleme, PV/VG/LV oluşturma, canlı genişletme/küçültme, swap | `W06` | Break-Fix `#4–#5` | [ ] |
| `EX200-Filesystems` | Dosya Sistemleri & `autofs` | XFS/ext4/vfat, UUID ile `/etc/fstab`, NFS + **`autofs`** otomatik bağlama, setgid/sticky bit | `W06` | Break-Fix `#5–#6` | [ ] |
| `EX200-Deploy` | Yazılım & Sistem Bakımı | **`DNF5`** yerel/uzak depolar, paket grupları, **`Flatpak`** remote & uygulama yönetimi, `chrony` NTP | `W07`, `W08` | Break-Fix `#7` | [ ] |
| `EX200-Network` | Temel & Üretim Ağı | `nmcli`/NetworkManager, IPv4/IPv6, statik route, hostname/DNS, bridge/VLAN/bonding, `tcpdump` | `W09`, `W11` | Break-Fix `#11–#15` | [ ] |
| `EX200-Users` | Kullanıcı & Grup Yönetimi | Kullanıcı/grup oluşturma, ikincil gruplar, `chage` parola politikası, `visudo`/`/etc/sudoers.d` | `W07` | Break-Fix `#8` | [ ] |
| `EX200-Security` | Güvenlik (`SELinux` & `firewalld`) | Enforcing SELinux (`semanage`, `restorecon`, boolean, port), `firewalld` zone/service/rich-rule + `nftables` | `W08`, `W10` | Break-Fix `#9`, `#13` | [ ] |
| `EX200-Mock` | **Zamanlı Mock Sınav** | İnternetsiz 3 saatlik tam lab sınavı + tam reboot sonrası kalıcılık doğrulaması | `W13` | `labs/q1-linux-network-breakfix/` | [ ] |

---

## Bölüm 2 — RHCE (`EX294` — Ansible Automation) · Q3 (`W31–W39`)

| Kod | EX294 Hedef Alanı | Kapsam (Modern Ansible Standardı) | Hedef Hafta | Lab / Doğrulama | Durum |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `EX294-Core` | Temel Ansible Kurulumu | Envanter (statik & dinamik), `ansible.cfg`, paralelizm, privilege escalation, faktörler (`facts`) | `W31` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-EE` | Modern Araç Zinciri | **`ansible-navigator`** kullanımı ve **Execution Environments (EE)** konteynerleri | `W31` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-Roles` | Roller, Jinja2 & Akış | Tekrar kullanılabilir roller, `Galaxy`/koleksiyonlar, Jinja2 şablonları, `handlers`, `blocks/rescue`, döngüler, koşullar | `W32` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-Vault` | Sır Yönetimi | `ansible-vault` şifreli dosya/değişkenler, parola dosyası ve CI uyumlu sır akışı | `W32` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-SysRoles` | Resmi Sistem Rolleri | **`rhel-system-roles`** (`timesync`, `storage`, `network`, `firewall`, `selinux`) ile üretim konfigürasyonu | `W32` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-Admin` | Sistem Görevlerinin Otomasyonu | Paket/depo, kullanıcı/SSH/FreeIPA, LVM/dosya sistemi, `firewalld`/SELinux, zamanlanmış işler, servis yönetimi | `W33`, `W34` | `labs/q3-iac-datacenter-automation/` | [ ] |
| `EX294-Mock` | **Zamanlı Mock Sınav** | 4 saatlik tam EX294 simülasyonu + idempotency (ikinci koşuda `changed=0`) doğrulaması | `W39` | `labs/q3-iac-datacenter-automation/` | [ ] |
