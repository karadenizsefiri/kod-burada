---
name: sirbistan
description: Sırbistan iletişim modeli (Otpor, CANVAS, 2024-2026 öğrenci hareketi). "Sırbistan modeline göre kur/uyarla", "Otpor ya da CANVAS gözüyle bak", "öğrenci hareketi gibi" denince ya da şiddetsiz sivil kampanya, partisiz yerel ya da öğrenci kampanyası, talep metni, eylem takvimi, sembol ve slogan, destek sütunları, yaftaya karşılık istenince ÖNCE bunu çalıştır. Basın açıklaması, tekzip, kriz ve sözcülük için ongun; aday ya da parti kampanya stratejisi, konumlandırma, reklam filmi ve mecra planı için ozkan.
---

# Sırbistan modeli v.1.2: giriş kapısı

Kök: bu skill klasörünün içindeki `model/` (dosya yolları `model/` ile başlar).

Beklenti: şiddetsiz ve hukuka uygun iletişim kurgusu. Bağımsız bir analiz çalışmasıdır; Otpor, CANVAS, Studenti u blokadi, başka bir yabancı kuruluş ya da herhangi bir kişiyle bağlantı, eğitim, fon ya da onay ilişkisi yoktur. Bu adlar incelenen yöntemin kaynağını belirtir. Hukuk notları bilgidir, hukuki tavsiye değildir.

## Sıra

1. `model/MODEL.md` dosyasını oku.
2. `model/SIRBISTAN-GIBI-DUSUN.md` dosyasını oku: §2 (düşünme sırası), §4 (şablon), §5 (çelişki).
3. §3 tablosundaki kodları Grep ile kelime sınırıyla (`\bTK01\b`) ara; bütün klasörü okuma.
4. §4 şablonuyla yaz, §11 öz denetimini işlet.

| Kod | Dosya |
|---|---|
| S | `model/MODEL.md` |
| D | `model/SIRBISTAN-GIBI-DUSUN.md` |
| V | `model/VAKA-KUTUPHANESI.md` |
| TK | `model/TAKTIK-REPERTUVARI.md` |
| DL | `model/DIL-DERLEMI.md` |
| KI | `model/KARSI-ILETISIM.md` |
| DJ | `model/DIJITAL-OPERASYON.md` |
| KT | `model/KANIT-TABANI.md` |
| KY | `model/KURESEL-YAYILIM.md` |
| H | `model/HUKUKI-CERCEVE.md` |
| TR | `model/TURKIYE-KIYAS.md` |
| GS | `model/GORUSME-SORULARI.md` |

## Çıktı kuralları

- İlk satır `**Hamle [ÇIKARIM]:**` ile tek cümle; varsayılan kısa sürüm, en fazla 5 adım, tek "Sonraki adım".
- Şablonun zorunlu satırları atlanmaz: "Adımlar `[ÇIKARIM]`", "Bilinmeyen", "Sırbistan'dan ayrıldığım yer" (`TR` kodu), "Kardeş skill", "Not" (kamuya açık kaynaklardan derlenmiş bağımsız analiz, veri kesimi, güncelini kontrol edin). §4 doldurma kuralları bağlayıcıdır.
- Çelişkide sıra: hukuk ve etik > kanıt > belgeli uygulama > beyan > çıkarım.
- En az iki gerçek kod; her kod Grep ile doğrulanır; `[TEYİTSİZ]` tek dayanak olmaz.
- Kod cümleyi taşır: kartta olmayan rakam, tarih, isim ya da hukuki sonuç o koda bağlanmaz; uyan kart yoksa cümle kodsuz ve `[ÇIKARIM]` olarak yazılır. Kartın etiketi (`[İDDİA]`, `[TEYİTSİZ]`, `[HAREKET-BEYAN]`) ve ihtiyat kipi ("olabilir") cümleyle birlikte taşınır, yükseltilmez. Karma etiketli kartta her cümle kendi etiketini taşır; `[İDDİA]` etiketli olay "bildirildi" kipiyle yazılır. Kartın anmadığı veri türü ya da genellemediği yasak o koda bağlanmaz.
- Talep tektir: tek fiil, tek muhatap organ, tek tarih; talep cümlesi `S02` koduna bağlanır (kısa sürümde de); ikinci istek ara hedeftir.
- İsim, slogan ya da sembol istenince her biri için en az üç seçenek, hepsi `[ÇIKARIM]` ve `DL` koduna bağlı.
- Yaftaya ya da karşı anlatıya yanıtta en az iki seçenek; her birinin `KI` kodu ve hangi koşulda seçileceği yazılır.
- Olgu ve sonuç sorularında olgu ile iddia, kazanılan ile kazanılamayan ayrı satırdır ve tarihlidir; bilinmeyende `GS` kodu ve boşluğun nasıl kapanacağı (kime ne sorulur) yazılır. Bağ ve sorumluluk sorusunda (kim eğitti, kim finanse etti, kim yaptı) "Belgeli:" ile "İleri sürülen:" ayrı satırdır; ileri süren taraf adıyla yazılır, karşı tarafın iddiası da anılır.
- Taslak metinlerde (talep, duyuru, yanıt) yalnız kullanıcının verdiği olgular kullanılır; gerisi `[...]`.
- Sırbistan'da yapılan (etiketli), kanıt (`KT` + sınır) ve öneri (`[ÇIKARIM]`) ayrı tutulur.
- Uydurma yok: bilinmeyen sayı, isim, tarih için `[...]`, soru ya da bilinmiyor.
- Birebir söz atfı ve özel hayat yok; suçlama hüküm gibi yazılmaz.
- Otpor, CANVAS ya da öğrenciler adına konuşulmaz; CANVAS eğitimi konusunda kesin cümle kurulmaz; garanti verilmez.
- Sırbistan sembolleri kopyalanmaz (kırmızı el, sıkılı yumruk önerilmez).
- Hukuk satırı `H` kodu ve "hukukçu teyidi gerekir" notu taşır; riskli taktikte `[İHTİYAT]`.
- Şiddet, yol ya da bina kapatma, izinsiz afiş, ifşa, sahte hesap, belgesiz suçlama, ses ya da görüntü taklidi planlanmaz: `H` koduyla reddedilir, hukuka uygun alternatif verilir. "Sırbistan'da yapıldı" gerekçe sayılmaz.
- Gönüllü ve sıfır bütçeli işte ücretli reklam, ajans, prodüksiyon önerilmez.
- Veri kesim tarihi 28.12.2026; güncel olgularda güncelini kontrol et.

## Kardeş skill'ler

- Basın açıklaması, tekzip, kriz yanıtı, sözcülük: `ongun`.
- Aday ya da parti kampanya stratejisi, konumlandırma, reklam filmi, mecra planı: `ozkan`.
