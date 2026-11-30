# Claude Code'da otomatik ekip

claude.ai Projeleri sürümüyle **aynı talimatları** kullanır (`ai-ekip/calisanlar/`). Fark: kopyala-yapıştır yok. CEO (Claude Code) çalışanları alt ajan olarak sırayla çalıştırır, çıktıları birbirine aktarır, onay noktalarında durur ve raporu Google Drive'a bırakır.

## Nerede okursun
**Google Drive → "AI Ekip Çıktıları"** klasörü. Her çalışma bir doküman: `YYYY-MM-DD · <Mod>`. En üstte tek sayfa rapor, altında her çalışanın tam çıktısı. Telefondan okunur.

Zamanlanmış her çalışma bitince telefonuna bildirim gelir.

## Otomatik takvim (Pacific saati)
| Ne zaman | Mod | Ne yapar |
|---|---|---|
| Hafta içi 05:47 | `sabah` | Gelen kutusu + takvim + açık onaylar → sabah raporu (sponsor teklifi varsa değerlendirme + Gmail taslağı) |
| Pazar 15:43 | `haftalik` | Makro takvim + 4 video konusu + haftalık plan → 2 konu seçmeni ister |
| Pazartesi 10:47 | `turkce-dunya` | Çarşamba paketi + Sheets tablosu → Pazartesi gece onaylayıp gönderirsin |
| Cuma 09:13 | `canli-taslak` | Canlı yayın akışı (geçici piyasa tablosu) |
| Cuma 13:23 | `canli-kapanis` | Kapanış rakamlarıyla tablo + yeni açılış cümlesi |

## ⚠️ Tek seferlik ayar: bağlantılar
Zamanlanmış görevler şu an Gmail, Google Takvim ve Google Drive bağlantısı **olmadan** kurulu. Bağlantı yokken de çalışırlar ama raporu Drive'a yazamazlar; çıktı yalnızca o oturumda ve bildirimde görünür. Sabah raporu da gelen kutusunu okuyamaz.

Düzeltmek için: claude.ai → Code → zamanlanmış görevler (Routines) → "AI Ekip · ..." ile başlayan 5 görevin her birini aç → bağlantılara **Gmail, Google Calendar, Google Drive** ekle (Sabah Raporu için üçü; diğerleri için Google Drive yeterli).

## Senin başlattıkların
Claude Code'da (bu repoda) yaz:

| Komut | Ne olur |
|---|---|
| `/ekip video 1 <konu>` | Araştırmacı → Senarist → **onayın** → Paketleme → Editör Brifi → **onayın** |
| `/ekip yayin-sonrasi canlı <YouTube linki>` | Başlık/açıklama/bölümler + Shorts → **onayın** → Sosyal Medya + editör kesim listesi |
| `/ekip yorumlar <YouTube linki>` | Yorum raporu + cevap taslakları |
| `/ekip sponsor <mail metni>` | Teklif değerlendirme + aylık paket karşılaştırması + cevap taslağı |
| `/ekip finans <CSV>` | Aylık kapanış / ara kontrol / vergi listesi |
| `/ekip ders` | Haftalık çalışma planı |
| `onay video1` / `düzelt video1: ...` | Bekleyen zinciri sürdürür |

Zamanlanmış bir çalışmanın oturumunu açıp aynı yerde `onay ...` yazarak da devam ettirebilirsin.

## Güvenlik
- Hiçbir şey gönderilmez, yayınlanmaz, ödenmez. Gmail'de yalnızca **taslak**.
- Onay noktaları atlanmaz.
- Talimatı değiştirmek istersen yalnızca `ai-ekip/calisanlar/` içindeki dosyayı değiştir; iki sürüm de oradan okur.

## Not: dal (branch)
Bu dosyalar şu an `claude/gifted-dirac-i4og9i` dalında. Zamanlanmış görevler çalışırken bu dalı kendileri açar. `/ekip` komutunun her yeni oturumda doğrudan görünmesi için dalı ana dala (main) birleştirmen gerekir.
