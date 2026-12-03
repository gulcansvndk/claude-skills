# Claude Code'da otomatik ekip

claude.ai Projeleri sürümüyle **aynı talimatları** kullanır (`ai-ekip/calisanlar/`). Fark: kopyala-yapıştır yok. CEO (Claude Code) çalışanları alt ajan olarak sırayla çalıştırır, çıktıları birbirine aktarır, onay noktalarında durur ve raporu Google Drive'a bırakır.

## Nerede okursun
**Google Drive → "🤖 Claude Çalışma Masası"** klasörü (diğer otomatik görevlerinle aynı yer). Her çalışma bir doküman: `YYYY-MM-DD · <Mod>`. En üstte tek sayfa rapor, altında her çalışanın tam çıktısı. Telefondan okunur.

Zamanlanmış her çalışma bitince telefonuna bildirim gelir.

## Otomatik takvim (Pacific saati)
AI Ekip, daha önce kurduğun üretim görevlerinin **üstünde** çalışır: üretimi onlar yapar, ekip planlar, kontrol eder ve raporlar.

| Ne zaman | Görev | Kim |
|---|---|---|
| Hafta içi 05:47 | Sabah raporu: hedef satırı + vadesi gelen sözler + gelen kutusu özeti (taslaksız) + takvim + diğer görevlerin hazır/bekleyen çıktıları | **AI Ekip** |
| Pazar 15:43 | Hedef panosu (4.000 saat · ABD %20 · sponsor) + 3 büyüme hamlesi + makro takvim + 7 günlük plan; ayın ilk Pazarı aylık büyüme planı | **AI Ekip** |
| Cuma 13:23 | Kapanış güncellemesi: haftalık kapanış rakamları + yeni açılış cümlesi (canlı 14:15) | **AI Ekip** |
| Salı 04:37 | Türkçe Dünya paketi (09:50'de bakarsın, Çarşamba 10:30 çekim) | Üretim görevi |
| Salı–Cmt 05:13 | Mail taslakları | Üretim görevi |
| Çarşamba 04:43 | Video 2 script + Cuma canlı araştırması | Üretim görevi |
| Perşembe 04:41 | Cuma canlı script + görseller + Video 1 yayın paketi | Üretim görevi |
| Cuma 05:52 | Canlı öncesi veri güncellemesi | Üretim görevi |
| Cumartesi 05:07 | Video 1 script + sponsor + haftalık rapor | Üretim görevi |

Durdurulan (üretim görevleriyle çakıştığı için): AI Ekip · Türkçe Dünya Paketi, AI Ekip · Cuma Canlı Taslak.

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

## Web sitesi bakımı (gulcansevindik.com)
Siteyi ekip yönetir; admin paneline girmen gerekmez. Her sabah raporunda sitenin açık olup olmadığı tek satırla yazar. Ayın ilk iş günü abone/izlenme rakamları ve "en çok izlenenler" kartları otomatik güncellenir (fiyatlar gizli kalır). Başka bir değişiklik için Claude Code'a tek cümle yazman yeterli.

## Düzeltme ve cevap: doküman yorumları
Raporlarda ya da herhangi bir ekip dokümanında yanlış, eksik ya da cevap gereken bir şey görürsen o satıra **Google Dokümanlar yorumu** bırak. Ertesi sabahki rapor son 3 günün yorumlarını okur, düzeltir ya da işe dönüştürür ve "YORUMLARIN" bölümünde ne yaptığını yazar. "Bundan sonra hep …" türü kalıcı kurallar onayına sunulur. Acil konular için doğrudan Claude Code sohbetine yaz.

## Güvenlik
- Hiçbir şey gönderilmez, yayınlanmaz, ödenmez. Gmail'de yalnızca **taslak**.
- Onay noktaları atlanmaz.
- Talimatı değiştirmek istersen yalnızca `ai-ekip/calisanlar/` içindeki dosyayı değiştir; iki sürüm de oradan okur.

## Not: dal (branch)
Dosyalar deponun varsayılan dalında. Zamanlanmış görevler ve `/ekip` komutu her yeni oturumda doğrudan buradan okur.
