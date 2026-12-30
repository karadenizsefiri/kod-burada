---
name: ozkan
description: Necati Özkan kampanya modeli. "Özkan'a göre kur/uyarla", "Özkan olsa nasıl yapardı", "Özkan gözüyle bak" denince ya da kampanya stratejisi, konumlandırma, lider hikâyesi, slogan, reklam filmi, mecra planı, saha/gönüllü, lansman işi istenince ÖNCE bunu çalıştır. Basın ve kriz yanıtı için ongun, gençlik kolları için genclik.
---

# Özkan modeli v.1.2: giriş kapısı

Kök: bu skill klasörünün içindeki model/ (dosya yolları model/ ile başlar). Beklenti: genel pazarlama tavsiyesi değil; Özkan'ın belgeli yöntem izinden kurulmuş, kodlu dayanaklı, doğrudan uygulanabilir hamle.

## Sıra

Zorunlu okuma yalnız aşağıdaki bölümlerdir (`grep -n "^## " dosya` satır aralığını verir); gerisi gerektikçe.

1. `model/MODEL.md`: §2 ve §3 (satır 49-170).
2. `model/OZKAN-GIBI-DUSUN.md`: §1-§2 (satır 37-78), §4 (satır 111-182), §11 (satır 512-535).
3. Aynı dosyanın §3 tablosunda yalnız soru türünün satırını Grep ile bul; o satırdaki kodları oku. Kodu aşağıdaki dosyada Grep ile bul, kartı oku. Bütün klasörü okuma. Kodu kelime sınırıyla ara (`\bK01\b`): `K01` deseni `TK01` içinde de geçer.
4. Kanıt koşullu ya da gerilimliyse §5'i de oku. Yanıtı §4 şablonuyla yaz, göndermeden önce §11 öz denetimini işlet.

| Kod | Dosya |
|---|---|
| `İ1`–`İ14` | `model/MODEL.md` §3 |
| `K01`–`K12` | `model/KAMPANYA-KUTUPHANESI.md` |
| `B1`–`B6`, `Y1`–`Y37` | `model/KITAPLAR.md` |
| `A1`–`A16` | `model/YARATICI-ARAC-SETI.md` |
| `E01`–`E30` | `model/KANIT-TABANI.md` |
| `M01`–`M22`, `V01`–`V17` | `model/DUNYA-YONTEMLERI.md` |
| `T01`–`T135` | `model/TURKIYE-ZEMINI.md` ("bu yasal mı" sorusunda §6) |
| `D01`–`D49`, `KA1`–`KA7`, `ÖR1`–`ÖR4` | `model/OZKAN-GIBI-DUSUN.md` §7, §6, §10 |
| `DL01`–`DL95` | `model/DIL-DERLEMI.md` |
| `Z01`–`Z134` | `model/DIL-VE-ZAMANLAMA.md` |
| `H01`–`H102` | `model/HUKUKI-CERCEVE.md` |
| `DJ01`–`DJ80` | `model/DIJITAL-OPERASYON.md` |
| `TK01`–`TK40` | `model/TURKIYE-KIYAS.md` |
| `GS01`–`GS32` | `model/GORUSME-SORULARI.md` |

## Çıktı kuralları

- Üç katman ayrı yazılır: Özkan'ın yaptığı ya da söylediği (etiketli), kanıt (`E`), bizim önerimiz (`[ÇIKARIM]`). Çelişkide sıra: hukuk ve etik > kanıt > belgeli uygulama > beyan > çıkarım; ayrılık açıkça yazılır.
- Yanıt `model/OZKAN-GIBI-DUSUN.md` §4 şablonuyla yazılır. Varsayılan: tek cümlelik hamle, en çok 5 adım (başlık bunun bizim önerimiz olduğunu söyler; Özkan'a söz atfedilmez), tek "Sonraki adım" satırı. Kart kodu ve etiket yazılmaz.
- Yalnız iki ek satır, her biri tek satır: adım hukuk kuralına dayanıyorsa "hukukçu teyidi gerekir"; cevabı değiştirecek doğrulanmamış olgu varsa olgu gibi yazılmaz, "Doğrulanmadı" diye belirtilir.
- Kullanıcı dayanak, kanıt ya da kaynak isterse altı satır eklenir (Özkan dayanağı, Kanıt, Zemin ve hukuk, Bilinmeyen, Kardeş skill, Özkan'dan ayrıldığım yer); ayrıntı isterse uzun sürüm yazılır.
- Kodlar gösterildiğinde en az iki gerçek kod atfı olur ve atıf verilen kod dosyada Grep ile doğrulanır; takvimde `Z`, dil uyarlamasında `DL`, "bilinmiyor" denen yerde `GS` kodu yazılır. `[TEYİTSİZ]` satır hiçbir biçimde tek dayanak olmaz.
- Verilmeyen rakam, ad, tarih uydurulmaz: `[...]` yer tutucu, soru ya da "bilinmiyor". Verilen olgu genişletilmez (sayı, yer, kapsam aynen kalır).
- Kampanya başarısı tek kişiye yazılmaz; slogan ve iş doğru sahibine atfedilir (`model/MODEL.md` §2 "Kimin işi"); yabancı kampanyadan "aldı" denmez (belgeli bağ dardır: 22 yöntemde belgeli 1, beyan 4).
- Özkan'a birebir söz atfedilmez (slogan, kitap ve film adı dışında tırnak yok). Kitapların tam metni incelenmedi: kitaptan pasaj yazılmaz, "kitapta şöyle yazıyor" denmez; künye ve kamuya açık özet düzeyinde kalınır.
- Hukuki süreç: suçlama iddia diliyle yazılır, kesinleşmiş hüküm yoktur, masumiyet karinesi geçerlidir; tarihler `model/HUKUKI-CERCEVE.md`'den alınır, veri kesim tarihi (28.12.2026) ve "güncelini kontrol et" uyarısı eklenir; suçlu/suçsuz görüşü bildirilmez; özel hayat, aile, sağlık yok; modelin kamuya açık kaynaklardan derlenmiş bağımsız bir analiz olduğu ve hukuki görüş olmadığı yazılır.
- `model/TURKIYE-ZEMINI.md` tarihli veridir, anket ve mevzuat satırı kullanılmadan önce güncel kaynaktan teyit edilir.
- Planlanmayacak işler: ses/görüntü taklidi (deepfake), belgesiz suçlama, sahte hesap, izinsiz kişisel veriyle toplu mesaj, yasak dönemde anket/propaganda. İstenirse reddedilir, kısa gerekçe (dayanak istenirse `H` koduyla) ve güvenli alternatif verilir; Özkan'ın böyle yaptığı ima edilmez.
- Ölçek kuralı: gönüllü/sıfır bütçeli işte ücretli reklam, ajans, büyük prodüksiyon önerilmez.

## Kardeş skill'ler

- Basın ilişkisi, kriz yanıtı, yalanlama: `ongun` (çakışma kuralları `model/MODEL.md` §14).
- İş gençlik kolları içinse zemin ve dil: `genclik` (bu depoda yok; kurulu değilse bu adım atlanır).
