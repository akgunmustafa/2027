# 2027 Mühendislik Anayasası (Odak, Ritim ve OPSEC Kuralları)

> *"İnsanların başaramadığı şey daha iyi bir plan bulmak değil, seçtiği tek plana 52 hafta sadık kalmaktır."*

---

## 1. Kuzey Yıldızı
2027 yılı boyunca tek teknik odak: **Derin Sistem & Altyapı Mühendisliği** (`Linux + Proxmox VE + Ağ/Firewall + IaC Otomasyon + Altyapı Güvenliği`). Her çeyrekte çalışan, doğrulanabilir ve belgelenmiş **1 Amiral Altyapı Çıktısı** üretmek; yıl sonunda 4 üretim-seviyesi portföy projesi, ~45+ çift dilli (`EN / TR`) teknik yazı ve `EX200 v10` / `EX294` sınav-seviyesi pratik yetkinlik elde etmek.

---

## 2. Kırılmaz Zaman Tabanı (Tükeniş Kalkanı)
Bu maraton yüksek motivasyon patlamalarına değil, en yorgun günde bile sürüklenmeden işleyen **taban ritme** dayanır:
- **Hafta içi (`Pzt–Cum`):** Günde `1.5 – 2 saat` garanti taban (lab/uygulama + `10–15 dk` günlük TIL notu).
- **Hafta sonu (`Cmt + Paz` toplam):** `3 – 4 saat` garanti taban (`2–3 saat` uygulamalı lab milestone'u + `45–60 dk` haftalık değerlendirme, İngilizce teknik inceleme ve gelecek hafta kilidi). Müsait olunan hafta sonlarında bonus genişleme.
- **Akademik Koruma Pencereleri:** Sınav dönemlerinde (`W00–W02`, `W14–W15`, `W22–W23`) teknik tempo bilinçli olarak minimum bakım moduna çekilir; diploma kırmızı çizgidir.

---

## 3. 3 Soruluk "HAYIR" Karar Filtresi
2027 içinde gelen her yeni yan proje, yeni AI uygulaması fikri, eğitim veya ek iş teklifi şu 3 sorudan geçer. **Bir tanesi bile "Hayır" ise fikir anında reddedilir ve `2028-park` listesine kaldırılır:**
1. Bu iş 2027 akademik tamamlama hedefimi veya aktif çeyreğin **Amiral Çıktısını** doğrudan hızlandırıyor mu?
2. 31 Aralık 2027'deki **"derin Linux / Proxmox / Altyapı Mühendisi"** profilime dışarıdan doğrulanabilir somut kanıt ekliyor mu?
3. Mevcut kırılmaz zaman tabanımı (`1.5–2 sa` hafta içi + `3–4 sa` hafta sonu) bozmadan içine sığıyor mu?

---

## 4. Kriz ve Süreklilik Protokolü
- **Minimum Canlılık Modu:** Aşırı yoğun iş, nöbet veya hastalık gününde `1.5 saat` çıkmazsa plan iptal edilmez; yalnızca **10 dakikalık tek bir mikro temas** (1 TIL satırı veya kısa teknik not) günü kurtarır.
- **2 Gün Kuralı:** Üst üste 2 gün sıfır temas yasaktır.
- **Çıktı Önceliği:** Pasif video/doküman tüketimi ilerleme sayılmaz. İlerleme = çalışan konfigürasyon, Break-Fix runbook'u, otomasyon kodu veya yayınlanmış teknik yazı.

---

## 5. Çift Dilli Üretim & İngilizce Gelişim Döngüsü
1. Haftalık teknik yazı önce **Türkçe** (`tr.md`) olarak, gerçek lab bulgularına dayanarak yazılır.
2. Ardından İngilizce teknik çeviri bireysel çabayla hazırlanır, hafta sonu gözden geçirme oturumunda teknik İngilizce açısından düzeltilir ve final `en.md` yayına alınır.
3. Public blog `EN / TR` geçişli olarak yayınlanır; teknik paylaşımlar hem global hem yerel mühendislik topluluğuna açık biçimde paylaşılır.

---

## 6. OPSEC ve Gizlilik İlkesi (Sıfır Tolerans)
- Bu kamuya açık repoda yalnızca kişisel ev labında ve izole test sunucularında üretilen anonim, temiz mühendislik içerikleri bulunur.
- Gerçek kurum bilgileri, iç ağ IP/etki alanları, canlı üretim sunucusu erişim bilgileri, kişisel kimlik/iletişim bilgileri (PII) veya makineye özel mutlak dosya yolları asla commitlenmez.
- Her push öncesinde `python3 araclar/hafta.py check` otomatik doğrulaması zorunludur.
