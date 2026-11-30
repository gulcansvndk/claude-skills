# Yapay Zekâ Ekibi — Gulcan Sevindik Media LLC

15 çalışan, 7 departman, maaş yok. Her çalışan claude.ai'de ayrı bir **Proje**: kendi talimatı, kendi dosyaları, kendi sohbet geçmişi var.

```
SEN işi söylüyorsun → CEO işi dağıtıyor → ekipler işi yapıyor → sana tek sayfa rapor dönüyor
```

## Dosyalar

| Dosya | Ne |
|---|---|
| [`00-sirket-profili.md`](00-sirket-profili.md) | Şirket bilgisi — **her projeye** yüklenir |
| [`01-ekip-plani.md`](01-ekip-plani.md) | Şirket şeması, zincirler, haftalık ritim |
| [`calisanlar/`](calisanlar/) | 15 çalışanın talimatı (kopyala-yapıştır hazır) |
| [`claude-code/`](claude-code/) | **Otomatik sürüm**: zamanlanmış çalışmalar, `/ekip` komutu, Drive raporları |

## Kurulum — ilk gün ~60 dk

### 1 · Şirket profilini kontrol et (5 dk)
Profil Media Kit 2026 verileri, fiyatlar ve takvimle dolduruldu; açık bilgi kalmadı.

### 2 · Önce bu 5 çalışanı kur (30 dk)
Hepsini birden kurma. İlk hafta çekirdek ekiple başla:

| Sıra | Çalışan | Neden önce |
|---|---|---|
| 1 | 01 · CEO | Her şeyi o dağıtıyor |
| 2 | 02 · Makro Takvim | Haftanın içerik gündemi |
| 3 | 03 · Araştırmacı | Rakam doğruluğu = kanalın itibarı |
| 4 | 04 · Senarist | En çok vakit kazandıran |
| 5 | 05 · Canlı Yayın | Her Cuma lazım |

**Her çalışan için:**
1. claude.ai → **Projects → Create project**
2. Proje adı: dosyadaki "Proje adı" (ör. `01 · CEO`)
3. **Project knowledge** → `00-sirket-profili.md` yükle (+ dosyada yazan ek dosyalar). Şablon Kütüphanesi gerekiyorsa Google Drive'dan PDF/metin olarak indirip yükle ya da Drive bağlantısıyla ekle.
4. **Set project instructions** → dosyadaki ` ``` ` blokunun içini olduğu gibi yapıştır
5. Dosyada "Web araması açık" ya da "Connectors" yazıyorsa sohbet ekranından aç (Gmail, Google Calendar)

### 3 · İlk gerçek işi ver (15 dk)
`02 · Makro Takvim` projesinde yeni sohbet aç ve yaz:
> Gelecek haftanın makro takvimini çıkar.

Çıktının sonundaki **SIRADAKİ:** blokunu kopyala → `03 · Araştırmacı` projesine yapıştır. Zincir böyle ilerler.

### 3b · Çalışanı eğit: düzeltmeyi talimata yaz (her çalışan için ilk 3–4 iş)
İlk çıktı tam istediğin gibi gelmeyebilir. Bu normal; çalışan bu döngüyle oturur:
1. Neyi beğenmediğini aynı sohbette söyle (ör. "hook çok uzun, rakamla başlasın").
2. Sonra şunu yaz:
   > Bu düzeltmeyi talimatına ekleyeceğim cümle olarak yaz.
3. Çıkan cümleyi projenin talimat alanına, ilgili başlığın altına ekle.
4. Aynı cümleyi `ai-ekip/calisanlar/` içindeki dosyaya da ekle (ya da bana söyle, ben eklerim) — otomatik sürüm de oradan okuyor.

3–4 işten sonra çalışan istediğin gibi çalışır. Talimata eklenen her düzeltme kalıcıdır; sohbette söylenen değildir.

### 4 · İkinci hafta: kalan 10 çalışan
06–15 arası. **15 · Türkçe Dünya** her hafta Salı teslimi olduğu için ilk sıraya al. Sırası önemli değil; en çok vakit kaybettiğin işten başla.

## Günlük kullanım

| Ne zaman | Nerede | Ne yazıyorsun |
|---|---|---|
| Her sabah | `01 · CEO` | `sabah raporu` (+ dünkü çıktıları yapıştır) |
| Pazar akşamı | `01 · CEO` | `haftalık plan` |
| Yeni bir iş | `01 · CEO` | `görev: sponsorlu bir video hazırla, marka X` |
| Zincir | Bir sonraki çalışan | Önceki çıktının **SIRADAKİ:** bloku |

**Altın kural:** Her çalışan için **haftada bir yeni sohbet** aç. Uzun sohbetler yavaşlar ve eski bilgiyle karışır. Kalıcı bilgi talimatta ve proje dosyalarında durur, sohbette değil.

## Yeni çalışan eklemek

Herhangi bir sohbete yapıştır:
> Ekibime yeni bir çalışan ekliyorum: [görevi]. Şu başlıklarla talimatını yaz: kim olduğu, tek işi, hangi bilgiyle çalıştığı, işi hangi biçimde teslim edeceği, ne zaman durup bana soracağı, hiç yapmayacakları ve çıktının sonundaki SIRADAKİ bloku. Benim adıma hiçbir şeyi göndermesin, her şeyi taslak olarak bıraksın.

Kural: **bir çalışan = bir iş.** Bir çalışan iki iş yapıyorsa ikiye böl.

## Güvenlik kuralları (bütün ekip için)

- Hiçbir çalışan senin adına **göndermez, yayınlamaz, ödemez, imzalamaz.** Her şey taslak.
- Gmail bağlantısı yalnızca **13 · Gelen Kutusu** ve **01 · CEO**'da açık. Diğerlerinde açma.
- Rakamlar: Senaryoya yalnızca **03 · Araştırmacı**'nın "DOĞRULANDI" dediği rakamlar girer.

## Kişisel bilgi ve veri güvenliği
Bir dosyayı projeye yüklemeden önce:
- **claude.ai → Ayarlar → Gizlilik:** sohbetlerinin model eğitiminde kullanılıp kullanılmayacağını kontrol et ve tercihini bilinçli yap.
- **Banka/kart dökümü (Finans):** hesap ve kart numaralarını sil ya da son 4 hane bırak; yalnızca tarih, açıklama, tutar sütunları yeter.
- **Asla yükleme:** SSN, vergi kimlik numarası, banka giriş bilgileri, pasaport/vize belgeleri, şifreler.
- **İzleyici ve sponsor kişileri:** isim ve e-posta listelerini projeye kalıcı dosya olarak yükleme; gerektiğinde sohbete o iş için yapıştır.
- **Türkçe Dünya producer formu:** kuruma ait dosya; projeye boş şablonu yükle, dolu formu değil.

## Ölçek

Bu 15 kişilik çekirdek ekip. Bir departman darboğaz olursa böl:
- **Shorts** → Shorts Kesici + Shorts Başlık Yazarı
- **Sosyal Medya** → Instagram + X + LinkedIn (3 ayrı çalışan)
- **Sponsorluk** → Teklif Değerlendirici + Proaktif Satış
- **Araştırmacı** → Veri Doğrulayıcı + Grafik Verisi Hazırlayıcı (FRED serileri)
